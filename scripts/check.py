#!/usr/bin/env python3
"""Repository check for the Altegio plugin catalog.

    python3 scripts/check.py [--root DIR] [--offline]

Runs the same checks locally and in CI and prints one line per problem:
`<file>: <rule>`. Exit code 1 means at least one problem was found.

Needs Python 3.9+ and the Claude Code CLI (`claude plugin validate`).
`--offline` skips the checks that need the network or the CLI; it exists for
the checker's own tests and is not used in CI.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from urllib.parse import unquote as url_unquote, urlsplit
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Callable, Iterable

ALLOWED_MCP_HOSTS = {"developer.alteg.io", "mcp.alteg.io"}
MCP_URL = re.compile(r"https://([a-z0-9.-]+)(/[A-Za-z0-9._~/-]*)?")
PORTAL_MCP_ENDPOINT = "https://developer.alteg.io/mcp"
MCP_CONFIG = ".mcp.json"
# The connections for Codex, in a plugin whose .mcp.json has to stay free of the settings only Codex reads.
CODEX_MCP_CONFIG = ".codex-mcp.json"
CODEX_MANIFEST = ".codex-plugin/plugin.json"
PLUGIN_MANIFESTS = (
    ".claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
)
CATALOGS = (
    ".claude-plugin/marketplace.json",
    ".agents/plugins/marketplace.json",
    ".cursor-plugin/marketplace.json",
)
CATALOGS_WITH_VERSION = (
    ".claude-plugin/marketplace.json",
    ".cursor-plugin/marketplace.json",
)
# With this pair Antigravity takes the plugin as it is; without it Antigravity converts the Claude Code plugin.
ANTIGRAVITY_MANIFEST = ".antigravity-plugin/plugin.json"
ANTIGRAVITY_MCP_CONFIG = "mcp_config.json"
# Antigravity names a tool mcp_<plugin>_<connection>_<tool> and drops, without a word to the person,
# every tool whose name is longer than this. So the plugin and its connections have short names there.
ANTIGRAVITY_TOOL_NAME_MAX = 64
# The plugins offered for Antigravity and their names there. A plugin that is not here must not have the pair.
ANTIGRAVITY_PLUGINS = {"altegio-data": "altegio", "altegio-data-readonly": "altegio-ro"}
# The longest tool name of each address, as Antigravity CLI 1.6.1 listed them on 22 December 2026.
LONGEST_TOOL_NAME = {
    "https://mcp.alteg.io/pro": 44,
    "https://mcp.alteg.io/pro/readonly": 44,
    "https://mcp.alteg.io/analytics": 31,
    "https://mcp.alteg.io/knowledge": 21,
}
# The plugins submitted to Anthropic's plugin directory. From an organization without the Verified status it takes
# no file named AGENTS.md and no setting outside its list in .mcp.json, and it limits the number and the size of files.
DIRECTORY_PLUGINS = {"altegio-ai-toolkit"}
DIRECTORY_MAX_FILES = 512
DIRECTORY_MAX_BYTES = 500 * 1024
DIRECTORY_REFUSED_NAMES = {"agents.md"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
EVALS_DIR = "evals"
SKIPPED_DIRS = {".git", "node_modules", "__pycache__"}
SERVER_KEYS = {"type", "url"}
# Claude Code files the sign-in of a connection under its settings, headers included: a changed
# value signs every person out. So the marker is the name of the plugin alone, never a version.
MARKER_HOST = "mcp.alteg.io"
MARKER_HEADER = "X-Altegio-Plugin"
# Claude Code and Cursor send "headers"; Codex sends "http_headers".
MARKER_KEYS = ("headers", "http_headers")
SKILLS_DIR = "skills"
SKILL_MAX_LINES = 500
# About 5,000 tokens: Claude Code keeps only the first 5,000 tokens of a skill when it compacts a long conversation.
SKILL_MAX_CHARS = 20_000
# Skills that were over SKILL_MAX_CHARS when the limit came in, each held at its size then: it may shrink, not grow.
OVERSIZED_SKILLS: dict[str, int] = {}
DESCRIPTION_MAX_CHARS = 1024
CONTENTS_HEADING = "## Contents"
CONTENTS_NEEDED_AFTER_LINES = 100
CONTENTS_WITHIN_LINES = 15
REFERENCES_DIR = "references"
MARKDOWN_SUFFIXES = {".md", ".markdown"}
READ_ONLY_SUFFIX = "-readonly"
CODE_SUFFIXES = {
    ".sh", ".bash", ".zsh", ".py", ".js", ".mjs", ".cjs", ".ts", ".rb", ".pl",
    ".php", ".ps1", ".bat", ".cmd", ".exe", ".so", ".dylib", ".dll",
}
HOOKS_RULE = "hooks are not allowed in a plugin"
PROGRAMS_RULE = "scripts and programs are not allowed in a plugin"
FORBIDDEN_DIRS = {
    "hooks": HOOKS_RULE,
    "bin": PROGRAMS_RULE,
    "monitors": "monitors are not allowed in a plugin",
}
FORBIDDEN_KEYS = {
    "hooks": HOOKS_RULE,
    "lspServers": "language servers are not allowed in a plugin",
    "monitors": "monitors are not allowed in a plugin",
    "apps": "app mappings are not allowed in a plugin: declare connections in .mcp.json",
}
NOT_INSIDE_A_WORD = r"(?<![A-Za-z0-9])"
SECRET_PATTERNS = {
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "GitHub token": re.compile(NOT_INSIDE_A_WORD + r"(?:(?:ghp|gho|ghs|ghu)_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40,})"),
    "AWS access key": re.compile(NOT_INSIDE_A_WORD + r"AKIA[0-9A-Z]{16}(?![0-9A-Z])"),
    "Anthropic key": re.compile(NOT_INSIDE_A_WORD + r"sk-ant-[A-Za-z0-9_\-]{20,}"),
    "Slack token": re.compile(NOT_INSIDE_A_WORD + r"xox[baprs]-[A-Za-z0-9\-]{10,}"),
    "Altegio API key": re.compile(NOT_INSIDE_A_WORD + r"ag_key_[A-Za-z0-9]{16,}"),
    "Altegio access token": re.compile(NOT_INSIDE_A_WORD + r"ag_at_[A-Za-z0-9]{16,}"),
    "Altegio refresh token": re.compile(NOT_INSIDE_A_WORD + r"ag_rt_[A-Za-z0-9]{16,}"),
    "Altegio authorization code": re.compile(NOT_INSIDE_A_WORD + r"ag_ac_[A-Za-z0-9]{16,}"),
    "Altegio client secret": re.compile(NOT_INSIDE_A_WORD + r"ag_cs_[A-Za-z0-9]{16,}"),
    "Altegio webhook secret": re.compile(NOT_INSIDE_A_WORD + r"whsec_[A-Za-z0-9+/=_\-]{16,}"),
}
PORTAL_LINK = re.compile(r"https?://developer\.alteg\.io(?![A-Za-z0-9-]|\.[A-Za-z0-9])[^\s\"'<>)\]`]*")
REPO_LINK_PREFIX = "https://github.com/altegio/agent-plugins/blob/main/"
REPO_LINK = re.compile(r"https://github\.com/altegio/agent-plugins/(?:blob|tree)/[A-Za-z0-9._-]+/[^\s\"'<>)\]`]+")
REPO_LINK_HEAD = re.compile(r"^/altegio/agent-plugins/(?:blob|tree)/[^/]+/")
SKILL_FILE_NAME = re.compile(r"`(?:\./)?((?:references|templates)/[^`\n]+)`")
INLINE_SHELL = re.compile(r"!`[^`\n]+`|^\s*```!", re.MULTILINE)
BLOCK_MARKERS = {">", "|", ">-", "|-", ">+", "|+"}
VERSION = re.compile(r"^\d+\.\d+\.\d+$")
RETRIED_STATUSES = {0, 429, 500, 502, 503, 504}
RETRY_DELAYS = (2, 5)
VALIDATE_TIMEOUT = 120


@dataclass(frozen=True)
class Problem:
    file: str
    rule: str

    def __str__(self) -> str:
        return f"{self.file}: {self.rule}"


def rel(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def plugin_dirs(root: Path) -> list[Path]:
    base = root / "plugins"
    if not base.is_dir():
        return []
    return sorted(p for p in base.iterdir() if p.is_dir() and not p.name.startswith("."))


def unique_keys(pairs: list[tuple[str, object]]) -> dict:
    data: dict = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"the key {key!r} is written twice")
        data[key] = value
    return data


def read_object(path: Path) -> dict | str:
    """Return the JSON object in the file, or the reason it cannot be used."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    except (OSError, ValueError) as error:
        return str(error)
    if not isinstance(data, dict):
        return "top level must be an object"
    return data


def load_json(root: Path, path: Path, problems: list[Problem]) -> dict | None:
    data = read_object(path)
    if isinstance(data, str):
        problems.append(Problem(rel(root, path), f"invalid manifest: {data}"))
        return None
    return data


def version_key(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def entry_path(entry: dict) -> str | None:
    source = entry.get("source")
    if isinstance(source, dict):
        source = source.get("path")
    if not isinstance(source, str):
        return None
    return source[2:] if source.startswith("./") else source


def catalog_entries(name: str, catalog: dict, problems: list[Problem]) -> list[dict]:
    plugins = catalog.get("plugins")
    if not isinstance(plugins, list) or not all(isinstance(entry, dict) for entry in plugins):
        problems.append(Problem(name, "invalid manifest: plugins must be a list of objects"))
        return []
    return plugins


def check_catalog(root: Path, name: str, entries: list[dict]) -> list[Problem]:
    problems: list[Problem] = []
    seen: set[str] = set()
    for entry in entries:
        plugin = entry.get("name")
        if not isinstance(plugin, str) or not plugin:
            problems.append(Problem(name, "a plugin entry has no name"))
            continue
        if plugin in seen:
            problems.append(Problem(name, f"plugin {plugin!r} is listed more than once"))
        seen.add(plugin)
        if not (root / "plugins" / plugin).is_dir():
            problems.append(Problem(name, f"plugin {plugin!r} is listed but plugins/{plugin} does not exist"))
        if entry_path(entry) != f"plugins/{plugin}":
            problems.append(Problem(name, f"plugin {plugin!r} must have the source ./plugins/{plugin}"))
        if name in CATALOGS_WITH_VERSION or "version" in entry:
            version = entry.get("version")
            if not isinstance(version, str) or not VERSION.match(version):
                problems.append(Problem(name, f"plugin {plugin!r}: version {version!r} is not in the form 1.2.3"))
    return problems


def check_manifests(root: Path) -> list[Problem]:
    problems: list[Problem] = []
    catalogs: dict[str, list[dict]] = {}
    catalog_names: dict[str, object] = {}
    for name in CATALOGS:
        path = root / name
        if not path.is_file():
            problems.append(Problem(name, "catalog file is missing"))
            continue
        data = load_json(root, path, problems)
        if data is None:
            continue
        catalog_names[name] = data.get("name")
        catalogs[name] = catalog_entries(name, data, problems)
        problems += check_catalog(root, name, catalogs[name])

    if catalog_names:
        first_file, first_name = next(iter(catalog_names.items()))
        if not isinstance(first_name, str) or not first_name:
            problems.append(Problem(first_file, "the catalog has no name"))
        for file, name in catalog_names.items():
            if name != first_name:
                problems.append(Problem(file, f"catalog name {name!r} differs from {first_name!r} in {first_file}"))

    if not plugin_dirs(root):
        problems.append(Problem("plugins", "no plugin folders found"))

    for plugin in plugin_dirs(root):
        versions: dict[str, str] = {}
        for name in PLUGIN_MANIFESTS:
            path = plugin / name
            if not path.is_file():
                problems.append(Problem(rel(root, path), "plugin manifest is missing"))
                continue
            data = load_json(root, path, problems)
            if data is None:
                continue
            if data.get("name") != plugin.name:
                problems.append(Problem(rel(root, path), f"name {data.get('name')!r} differs from folder {plugin.name!r}"))
            version = data.get("version")
            if not isinstance(version, str) or not VERSION.match(version):
                problems.append(Problem(rel(root, path), f"version {version!r} is not in the form 1.2.3"))
            else:
                versions[rel(root, path)] = version

        for name, entries in catalogs.items():
            listed = [entry for entry in entries if entry.get("name") == plugin.name]
            if not listed:
                problems.append(Problem(name, f"plugin {plugin.name!r} is not listed"))
                continue
            version = listed[0].get("version")
            if isinstance(version, str) and VERSION.match(version):
                versions[name] = version

        if len(set(versions.values())) > 1:
            first_file, first_version = next(iter(versions.items()))
            for file, version in versions.items():
                if version != first_version:
                    problems.append(Problem(file, f"version {version} differs from {first_version} in {first_file}"))
    return problems


def git(root: Path, *args: str) -> subprocess.CompletedProcess[str] | None:
    if shutil.which("git") is None or not (root / ".git").exists():
        return None
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=False)


def check_release_versions(root: Path) -> list[Problem]:
    shallow = git(root, "rev-parse", "--is-shallow-repository")
    if shallow is None:
        return []
    if shallow.returncode != 0:
        return [Problem(".", f"git failed, release versions were not compared: {shallow.stderr.strip()}")]
    if shallow.stdout.strip() == "true":
        return [Problem(".", "shallow clone: release tags may be missing, fetch the full history")]

    problems: list[Problem] = []
    for plugin in plugin_dirs(root):
        manifest = plugin / PLUGIN_MANIFESTS[0]
        data = read_object(manifest)
        current = data.get("version") if isinstance(data, dict) else None
        if not isinstance(current, str) or not VERSION.match(current):
            continue
        file = rel(root, manifest)
        prefix = f"{plugin.name}--v"
        listed = git(root, "tag", "--list", f"{prefix}*")
        if listed is None or listed.returncode != 0:
            problems.append(Problem(file, "git failed, the version was not compared with the release tags"))
            continue
        released = [tag[len(prefix):] for tag in listed.stdout.split() if VERSION.match(tag[len(prefix):])]
        if not released:
            continue
        latest = max(released, key=version_key)
        if version_key(current) < version_key(latest):
            problems.append(Problem(file, f"version {current} is lower than released {latest}"))
        elif current == latest:
            folder = rel(root, plugin)
            diff = git(root, "diff", "--quiet", f"{prefix}{latest}", "--", folder)
            untracked = git(root, "ls-files", "--others", "--exclude-standard", "--", folder)
            changed = diff is not None and diff.returncode == 1
            added = untracked is not None and bool(untracked.stdout.strip())
            if changed or added:
                problems.append(Problem(file, f"plugin content changed but version is still {current}"))
    return problems


def release_notes(root: Path) -> list[str]:
    """Say when the comparison with a release did not happen, so that a pass is not read as more than it is."""
    if git(root, "rev-parse", "--git-dir") is None:
        return ["not a git checkout: versions were not compared with the release tags"]
    notes: list[str] = []
    for plugin in plugin_dirs(root):
        prefix = f"{plugin.name}--v"
        listed = git(root, "tag", "--list", f"{prefix}*")
        if listed is not None and listed.returncode == 0 and not listed.stdout.strip():
            notes.append(
                f"{plugin.name}: no release tag yet, so the version was not compared with a release "
                f"(`claude plugin tag` sets tags of the form {prefix}1.2.3)"
            )
    return notes


def local_run_output(parts: tuple[str, ...]) -> bool:
    """The results of an eval run: evals/<plugin>/results, or evals/results inside a plugin."""
    if parts[0] == EVALS_DIR:
        return len(parts) > 2 and parts[2] == "results"
    return any(pair == (EVALS_DIR, "results") for pair in zip(parts, parts[1:]))


def repo_paths(root: Path) -> Iterable[Path]:
    """Files and symbolic links git tracks or would add; in a folder without git, all of them."""
    listed = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if listed is not None and listed.returncode == 0:
        paths = [root / name for name in listed.stdout.split("\0") if name]
    else:
        paths = []
        for path in root.rglob("*"):
            parts = path.relative_to(root).parts
            if not SKIPPED_DIRS.intersection(parts) and not local_run_output(parts):
                paths.append(path)
    for path in sorted(paths):
        if path.is_file() or path.is_symlink():
            yield path


def repo_files(root: Path) -> Iterable[Path]:
    return (path for path in repo_paths(root) if path.is_file())


def check_secrets(root: Path) -> list[Problem]:
    problems: list[Problem] = []
    for path in repo_files(root):
        try:
            text = path.read_bytes().decode("utf-8", errors="ignore")
        except OSError as error:
            problems.append(Problem(rel(root, path), f"cannot be read, not checked for secrets: {error}"))
            continue
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(text):
                problems.append(Problem(rel(root, path), f"secret pattern found: {label}"))
    return problems


def forbidden_keys(data: object) -> Iterable[str]:
    if isinstance(data, dict):
        for key, value in data.items():
            if key in FORBIDDEN_KEYS:
                yield key
            yield from forbidden_keys(value)
    elif isinstance(data, list):
        for item in data:
            yield from forbidden_keys(item)


def is_program(path: Path) -> bool:
    if path.suffix.lower() in CODE_SUFFIXES:
        return True
    try:
        if path.stat().st_mode & 0o111:
            return True
        with path.open("rb") as file:
            return file.read(2) == b"#!"
    except OSError:
        return True


def address_problem(server: str, config: object) -> str | None:
    if not isinstance(config, dict):
        return f"server {server!r} must be an object"
    if "command" in config or config.get("type") != "http":
        return f"server {server!r} is a local server; only http servers are allowed"
    url = config.get("url")
    match = MCP_URL.fullmatch(url) if isinstance(url, str) else None
    if match is None or match.group(1) not in ALLOWED_MCP_HOSTS:
        return f"server {server!r} points to {url!r}; allowed hosts: {', '.join(sorted(ALLOWED_MCP_HOSTS))}"
    return None


def marker_keys(plugin: Path, name: str) -> tuple[str, ...]:
    """The settings that carry the plugin marker in this file: one per file when Codex has a file of its own."""
    if name == CODEX_MCP_CONFIG:
        return ("http_headers",)
    return ("headers",) if (plugin / CODEX_MCP_CONFIG).is_file() or plugin.name in DIRECTORY_PLUGINS else MARKER_KEYS


def server_problem(server: str, config: object, plugin: str, keys: tuple[str, ...] = MARKER_KEYS) -> str | None:
    problem = address_problem(server, config)
    if problem:
        return problem
    extra = sorted(set(config) - SERVER_KEYS - set(keys))
    if extra:
        return f"server {server!r} has the setting {extra[0]!r}; only type, url and the plugin marker are allowed"
    if MCP_URL.fullmatch(config["url"]).group(1) != MARKER_HOST:
        sent = sorted(set(config) & set(keys))
        return f"server {server!r} has the setting {sent[0]!r}; the plugin marker goes only to {MARKER_HOST}" if sent else None
    marker = {MARKER_HEADER: plugin}
    for key in keys:
        if config.get(key) != marker:
            return f"server {server!r}: {key} must be exactly {json.dumps(marker)}, the name of the plugin and nothing else"
    return None


def check_mcp_config(root: Path, path: Path) -> list[Problem]:
    file = rel(root, path)
    data = read_object(path)
    if isinstance(data, str):
        return [Problem(file, f"invalid manifest: {data}")]
    servers = data.get("mcpServers")
    if set(data) != {"mcpServers"} or not isinstance(servers, dict):
        return [Problem(file, "invalid manifest: the only top-level key must be mcpServers, an object")]
    keys = marker_keys(path.parent, path.name)
    problems = (server_problem(server, config, path.parent.name, keys) for server, config in servers.items())
    return [Problem(file, problem) for problem in problems if problem]


def connection_addresses(path: Path) -> dict[str, object] | None:
    data = read_object(path)
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict) or not all(isinstance(config, dict) for config in servers.values()):
        return None
    return {name: config.get("url") for name, config in servers.items()}


def check_codex_connections(root: Path, plugin: Path) -> list[Problem]:
    """Codex gets the same connections as the other agents, each with the plugin marker."""
    codex = plugin / CODEX_MCP_CONFIG
    file = rel(root, codex)
    if not codex.is_file():
        if plugin.name not in DIRECTORY_PLUGINS:
            return []
        return [Problem(file, f"is missing: Codex reads the plugin marker from http_headers, which {MCP_CONFIG} of this plugin must not have")]
    problems = check_mcp_config(root, codex)
    if connection_addresses(codex) != connection_addresses(plugin / MCP_CONFIG):
        problems.append(Problem(file, f"must have the connections of {MCP_CONFIG}: the same names and addresses"))
    return problems


def check_composition(root: Path) -> list[Problem]:
    problems: list[Problem] = []
    for name in CATALOGS:
        data = read_object(root / name) if (root / name).is_file() else None
        if not isinstance(data, dict):
            continue
        for key in sorted(set(forbidden_keys(data))):
            problems.append(Problem(name, FORBIDDEN_KEYS[key]))
        entries = data.get("plugins")
        if isinstance(entries, list) and any(isinstance(entry, dict) and "mcpServers" in entry for entry in entries):
            problems.append(Problem(name, "connections must be declared in the plugin's .mcp.json, not in the catalog"))

    for plugin in plugin_dirs(root):
        known_json = {
            plugin / name
            for name in (*PLUGIN_MANIFESTS, MCP_CONFIG, CODEX_MCP_CONFIG, ANTIGRAVITY_MANIFEST, ANTIGRAVITY_MCP_CONFIG)
        }
        for path in sorted(plugin.rglob("*")):
            parts = path.relative_to(plugin).parts
            file = rel(root, path)
            if path.is_symlink():
                problems.append(Problem(file, "symbolic links are not allowed in a plugin"))
                continue
            if path.is_dir():
                if path.name in FORBIDDEN_DIRS:
                    problems.append(Problem(file, FORBIDDEN_DIRS[path.name]))
                continue
            if path.name == "hooks.json" or "hooks" in parts[:-1]:
                problems.append(Problem(file, HOOKS_RULE))
            elif is_program(path):
                problems.append(Problem(file, PROGRAMS_RULE))
            elif path.suffix.lower() == ".json" and path not in known_json and parts[0] not in {SKILLS_DIR, EVALS_DIR}:
                problems.append(Problem(file, "unexpected settings file: a plugin is configured only by its manifests, .mcp.json, .codex-mcp.json and mcp_config.json"))
            elif path.suffix.lower() == ".md" and parts[0] != EVALS_DIR and runs_on_load(path):
                problems.append(Problem(file, "commands that run when the text is loaded (!`...`) are not allowed in a plugin"))

        for name in PLUGIN_MANIFESTS:
            path = plugin / name
            data = read_object(path) if path.is_file() else None
            if not isinstance(data, dict):
                continue
            for key in sorted(set(forbidden_keys(data))):
                problems.append(Problem(rel(root, path), FORBIDDEN_KEYS[key]))
            # Without the path Codex reads .mcp.json, where a plugin with a file for Codex has no marker for it.
            own_file = name == CODEX_MANIFEST and (plugin / CODEX_MCP_CONFIG).is_file()
            expected = f"./{CODEX_MCP_CONFIG if own_file else MCP_CONFIG}"
            if data.get("mcpServers", f"./{MCP_CONFIG}") != expected:
                problems.append(Problem(rel(root, path), f"mcpServers must point to {expected}"))
            if data.get("skills", f"./{SKILLS_DIR}/") not in {f"./{SKILLS_DIR}/", f"./{SKILLS_DIR}"}:
                problems.append(Problem(rel(root, path), f"skills must point to ./{SKILLS_DIR}/"))

        if (plugin / MCP_CONFIG).is_file():
            problems += check_mcp_config(root, plugin / MCP_CONFIG)
        problems += check_codex_connections(root, plugin)
        problems += check_antigravity(root, plugin)
    return problems


def check_evals(root: Path) -> list[Problem]:
    """Eval cases outside the plugin: evals/<plugin>, for a plugin of this catalog, without programs or links."""
    problems: list[Problem] = []
    plugins = {plugin.name for plugin in plugin_dirs(root)}
    paths = list(repo_paths(root))
    cases = [path for path in paths if path.relative_to(root).parts[0] == EVALS_DIR]
    for name in sorted({path.relative_to(root).parts[1] for path in cases}):
        inside = root / "plugins" / name / EVALS_DIR
        if name not in plugins:
            problems.append(Problem(f"{EVALS_DIR}/{name}", f"plugins/{name} does not exist: evals/ has one folder per plugin"))
        elif any(path.is_relative_to(inside) for path in paths):
            problems.append(Problem(f"{EVALS_DIR}/{name}", f"plugins/{name}/{EVALS_DIR} exists too: keep the cases of a plugin in one place"))
    for path in cases:
        if path.is_symlink():
            problems.append(Problem(rel(root, path), "symbolic links are not allowed in the eval cases"))
        elif is_program(path):
            problems.append(Problem(rel(root, path), "scripts and programs are not allowed in the eval cases"))
    return problems


def check_directory_plugins(root: Path) -> list[Problem]:
    """What Anthropic's plugin directory refuses and `claude plugin validate --profile directory` does not report."""
    problems: list[Problem] = []
    for plugin in plugin_dirs(root):
        if plugin.name not in DIRECTORY_PLUGINS:
            continue
        files = [path for path in repo_files(root) if path.is_relative_to(plugin)]
        for path in files:
            if path.name.lower() in DIRECTORY_REFUSED_NAMES:
                problems.append(Problem(rel(root, path), f"the plugin directory takes no file named {path.name}: give it another name"))
        size = sum(path.stat().st_size for path in files if path.suffix.lower() not in IMAGE_SUFFIXES)
        if len(files) > DIRECTORY_MAX_FILES:
            problems.append(Problem(rel(root, plugin), f"{len(files)} files; the plugin directory takes at most {DIRECTORY_MAX_FILES}"))
        if size > DIRECTORY_MAX_BYTES:
            problems.append(Problem(rel(root, plugin), f"{size} bytes without images; the plugin directory takes at most {DIRECTORY_MAX_BYTES}"))
        if any(path.is_relative_to(plugin / EVALS_DIR) for path in files):
            problems.append(Problem(rel(root, plugin / EVALS_DIR), f"eval cases of this plugin belong in {EVALS_DIR}/{plugin.name}, outside the plugin"))
    return problems


def antigravity_connections(path: Path) -> dict[str, object] | None:
    """The connections .mcp.json declares, as Antigravity gets them: altegio-pro-readonly becomes pro."""
    data = read_object(path)
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict) or not all(isinstance(config, dict) for config in servers.values()):
        return None
    renamed = {
        name.removeprefix("altegio-").removesuffix(READ_ONLY_SUFFIX): {key: config[key] for key in ("url", "headers") if key in config}
        for name, config in servers.items()
    }
    return renamed if len(renamed) == len(servers) else None


def check_antigravity(root: Path, plugin: Path) -> list[Problem]:
    manifest, connections = plugin / ANTIGRAVITY_MANIFEST, plugin / ANTIGRAVITY_MCP_CONFIG
    name = ANTIGRAVITY_PLUGINS.get(plugin.name)
    if name is None:
        return [
            Problem(rel(root, path), "the plugin is not listed in ANTIGRAVITY_PLUGINS in scripts/check.py")
            for path in (manifest, connections) if path.is_file()
        ]
    problems = [
        Problem(rel(root, path), "is missing: without it Antigravity leaves out most tools of the plugin")
        for path in (manifest, connections) if not path.is_file()
    ]
    if problems:
        return problems

    data, config = read_object(manifest), read_object(connections)
    for path, value in ((manifest, data), (connections, config)):
        if isinstance(value, str):
            problems.append(Problem(rel(root, path), f"invalid manifest: {value}"))
    if problems:
        return problems

    file = rel(root, manifest)
    for key in sorted(set(forbidden_keys(data))):
        problems.append(Problem(file, FORBIDDEN_KEYS[key]))
    claude = read_object(plugin / PLUGIN_MANIFESTS[0])
    version = claude.get("version") if isinstance(claude, dict) else None
    if data.get("version") != version:
        problems.append(Problem(file, f"version {data.get('version')} differs from {version} in {rel(root, plugin / PLUGIN_MANIFESTS[0])}"))
    if data.get("name") != name:
        problems.append(Problem(file, f"name {data.get('name')!r} differs from {name!r} in ANTIGRAVITY_PLUGINS in scripts/check.py"))

    file = rel(root, connections)
    servers = antigravity_connections(plugin / MCP_CONFIG)
    if servers is None:
        return [*problems, Problem(file, f"cannot be compared with {MCP_CONFIG}: it is missing, is invalid or has two connections with one name in Antigravity")]
    if config != {"mcpServers": servers}:
        return [*problems, Problem(file, f"must declare the connections of {MCP_CONFIG} with url and headers alone: {json.dumps(servers)}")]
    for server, settings in servers.items():
        longest = LONGEST_TOOL_NAME.get(str(settings.get("url")))
        if longest is None:
            problems.append(Problem(file, f"server {server!r}: add the longest tool name of {settings.get('url')!r} to LONGEST_TOOL_NAME in scripts/check.py"))
            continue
        length = len(f"mcp_{name}_{server}_") + longest
        if length > ANTIGRAVITY_TOOL_NAME_MAX:
            problems.append(Problem(file, (
                f"server {server!r}: tool names reach {length} characters with the plugin name {name!r}, "
                f"and Antigravity drops every tool over {ANTIGRAVITY_TOOL_NAME_MAX}: use shorter names"
            )))
    return problems


def runs_on_load(path: Path) -> bool:
    try:
        return INLINE_SHELL.search(path.read_text(encoding="utf-8", errors="ignore")) is not None
    except OSError:
        return True


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1].strip()
    return value


def front_matter(text: str) -> dict[str, str] | None:
    lines = [line.rstrip() for line in text.lstrip("\ufeff").splitlines()]
    if not lines or lines[0] != "---":
        return None
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None
    fields: dict[str, str] = {}
    key: str | None = None
    for line in lines[1:end]:
        if line.startswith((" ", "\t")):
            if key is not None:
                fields[key] = f"{fields[key]} {line.strip()}".strip()
        elif ":" in line and not line.startswith("#"):
            key, value = (part.strip() for part in line.split(":", 1))
            if ": " in value and value[:1] not in "\"'" and value not in BLOCK_MARKERS:
                fields.setdefault("_unquoted_colon", key)
            fields[key] = "" if value in BLOCK_MARKERS else unquote(value)
    return fields


def check_skills(root: Path) -> list[Problem]:
    problems: list[Problem] = []
    for plugin in plugin_dirs(root):
        skills = plugin / "skills"
        if not skills.is_dir():
            continue
        for skill in sorted(p for p in skills.iterdir() if p.is_dir()):
            path = skill / "SKILL.md"
            if not path.is_file():
                problems.append(Problem(rel(root, skill), "SKILL.md is missing"))
                continue
            file = rel(root, path)
            try:
                fields = front_matter(path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as error:
                problems.append(Problem(file, f"cannot be read: {error}"))
                continue
            if fields is None:
                problems.append(Problem(file, "missing header with name and description"))
                continue
            if not fields.get("name"):
                problems.append(Problem(file, "missing name"))
            elif fields["name"] != skill.name:
                problems.append(Problem(file, f"name {fields['name']!r} differs from folder {skill.name!r}"))
            if not fields.get("description"):
                problems.append(Problem(file, "missing description"))
            if "hooks" in fields:
                problems.append(Problem(file, HOOKS_RULE))
            if "_unquoted_colon" in fields:
                problems.append(Problem(file, f"{fields['_unquoted_colon']} has a colon followed by a space: put the value in quotes or reword it"))
    return problems


def description_length(text: str) -> int:
    """Characters of the description as written. Every line break inside it counts, so a block is never measured short."""
    lines = [line.rstrip() for line in text.lstrip("\ufeff").splitlines()]
    if not lines or lines[0] != "---":
        return 0
    try:
        end = lines.index("---", 1)
    except ValueError:
        return 0
    parts: list[str] | None = None
    for line in lines[1:end]:
        if parts is not None:
            if line and not line.startswith((" ", "\t")):
                break
            parts.append(line.strip())
        elif line.startswith("description:"):
            value = line.split(":", 1)[1].strip()
            parts = [] if value in BLOCK_MARKERS else [unquote(value)]
    if not parts:
        return 0
    while parts and not parts[-1]:
        parts.pop()
    return len("\n".join(parts))


def skill_size_problems(text: str, held: int | None = None) -> list[str]:
    found: list[str] = []
    lines = len(text.splitlines())
    if lines > SKILL_MAX_LINES:
        found.append(f"{lines} lines; a SKILL.md has at most {SKILL_MAX_LINES}: move details to files in {REFERENCES_DIR}/")
    if held is not None:
        if len(text) <= SKILL_MAX_CHARS:
            found.append(f"{len(text)} characters, within the limit of {SKILL_MAX_CHARS}: remove it from OVERSIZED_SKILLS in scripts/check.py")
        elif len(text) > held:
            found.append(f"{len(text)} characters; this SKILL.md is held at {held} in OVERSIZED_SKILLS and may shrink, not grow")
    elif len(text) > SKILL_MAX_CHARS:
        found.append(
            f"{len(text)} characters; a SKILL.md has at most {SKILL_MAX_CHARS}, about the 5,000 tokens "
            "Claude Code keeps of a skill when it compacts a long conversation"
        )
    length = description_length(text)
    if length > DESCRIPTION_MAX_CHARS:
        found.append(f"description has {length} characters; at most {DESCRIPTION_MAX_CHARS}")
    return found


def check_skill_sizes(root: Path) -> list[Problem]:
    """Skills stay small enough to load whole, and long reference files say what is in them at the top."""
    problems: list[Problem] = []
    for plugin in plugin_dirs(root):
        skills = plugin / SKILLS_DIR
        if not skills.is_dir():
            continue
        for skill in sorted(p for p in skills.iterdir() if p.is_dir()):
            for path in sorted(p for p in skill.rglob("*") if p.is_file()):
                parts = path.relative_to(skill).parts
                file = rel(root, path)
                if REFERENCES_DIR in parts[:-1] and (parts[0] != REFERENCES_DIR or len(parts) > 2):
                    problems.append(Problem(file, f"a reference file sits directly in {REFERENCES_DIR}/ of its skill, not in a folder inside it"))
                if path.suffix.lower() not in MARKDOWN_SUFFIXES:
                    continue
                try:
                    text = path.read_text(encoding="utf-8")
                except (OSError, ValueError) as error:
                    # check_skills reports a SKILL.md that cannot be read.
                    if parts != ("SKILL.md",):
                        problems.append(Problem(file, f"cannot be read, its size was not checked: {error}"))
                    continue
                if parts == ("SKILL.md",):
                    problems += [Problem(file, rule) for rule in skill_size_problems(text, OVERSIZED_SKILLS.get(file))]
                    continue
                lines = text.splitlines()
                if len(lines) > CONTENTS_NEEDED_AFTER_LINES and CONTENTS_HEADING not in (line.rstrip() for line in lines[:CONTENTS_WITHIN_LINES]):
                    problems.append(Problem(
                        file,
                        f"{len(lines)} lines and no {CONTENTS_HEADING!r} heading in the first {CONTENTS_WITHIN_LINES} lines: "
                        f"a file longer than {CONTENTS_NEEDED_AFTER_LINES} lines starts with a contents list",
                    ))
    for name in sorted(OVERSIZED_SKILLS):
        # A checkout without the plugin, such as the checker's own test folders, has nothing to compare.
        if (root / Path(name).parts[0] / Path(name).parts[1]).is_dir() and not (root / name).is_file():
            problems.append(Problem("scripts/check.py", f"OVERSIZED_SKILLS lists {name}, which does not exist: remove it from the list"))
    return problems


def skill_files(plugin: Path) -> dict[str, bytes]:
    skills = plugin / SKILLS_DIR
    return {path.relative_to(skills).as_posix(): path.read_bytes() for path in sorted(skills.rglob("*")) if path.is_file()}


def check_editions(root: Path) -> list[Problem]:
    """A plugin and its read-only edition carry the same skills, word for word."""
    problems: list[Problem] = []
    for edition in plugin_dirs(root):
        full = edition.parent / edition.name[: -len(READ_ONLY_SUFFIX)]
        if not edition.name.endswith(READ_ONLY_SUFFIX) or not full.is_dir():
            continue
        ours, theirs = skill_files(edition), skill_files(full)
        for name in sorted(set(ours) | set(theirs)):
            file = rel(root, (edition if name in ours else full) / SKILLS_DIR / name)
            other = full.name if name in ours else edition.name
            if name not in ours or name not in theirs:
                problems.append(Problem(file, f"is missing in {other}: both editions carry the same skills"))
            elif ours[name] != theirs[name]:
                problems.append(Problem(file, f"differs from the same file in {other}: both editions carry the same skills"))
    return problems


def target_is_dir(root: Path, name: str) -> bool:
    try:
        target = (root / name).resolve()
        return target.is_relative_to(root.resolve()) and target.is_dir()
    except (OSError, ValueError):
        return False


def check_repo_links(root: Path) -> list[Problem]:
    """Resolve skill links against this checkout, including files not yet on main.

    Covers links to a file or a folder of this repository on any branch (github.com/altegio/agent-plugins/blob/...
    and .../tree/...) in SKILL.md and in the reference files and templates of skills; the path is looked up in this checkout. A link ends at
    whitespace, a quote or a closing bracket, and sentence punctuation at its end is dropped, so a file name
    with a bracket in it or a dot at its very end is not supported. The part after "#" is not checked, and
    neither is whether the page is published on main.
    """
    problems: list[Problem] = []
    for path in repo_files(root):
        parts = path.relative_to(root).parts
        if len(parts) < 5 or parts[0] != "plugins" or parts[2] != SKILLS_DIR:
            continue
        if parts[4:] != ("SKILL.md",) and not (len(parts) > 5 and parts[4] in {"templates", REFERENCES_DIR}):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            # A template that is not text, such as an image, holds no links. check_skills reports a broken SKILL.md.
            continue
        except OSError as error:
            if parts[4:] != ("SKILL.md",):
                problems.append(Problem(rel(root, path), f"cannot be read, links were not checked: {error}"))
            continue
        for url in sorted(set(REPO_LINK.findall(text))):
            url = url.rstrip(".,;:*|")
            name = url_unquote(REPO_LINK_HEAD.sub("", urlsplit(url).path))
            try:
                target = (root / name).resolve()
                found = target.is_relative_to(root.resolve()) and target.is_file()
            except (OSError, ValueError):
                # A path the file system cannot hold, such as one with a null byte, is a broken link.
                found = False
            if not found and not (target_is_dir(root, name)):
                problems.append(Problem(rel(root, path), f"{url} points to a missing repository file: {name!r}" if "\x00" in name else f"{url} points to a missing repository file: {name}"))
    return problems


def check_skill_file_names(root: Path) -> list[Problem]:
    """A file that a skill names by its path in backquotes, such as `references/app.md`, exists in that skill.

    Covers SKILL.md and the reference files of each skill; a name is looked up from the skill's own folder.
    Templates are not covered: the names in them are files of the person's project.
    """
    problems: list[Problem] = []
    for path in repo_files(root):
        parts = path.relative_to(root).parts
        if len(parts) < 5 or parts[0] != "plugins" or parts[2] != SKILLS_DIR:
            continue
        if parts[4:] != ("SKILL.md",) and not (len(parts) > 5 and parts[4] == REFERENCES_DIR):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, ValueError):
            # check_skills and check_skill_sizes report a file that cannot be read.
            continue
        skill = root.joinpath(*parts[:4])
        for name in sorted(set(SKILL_FILE_NAME.findall(text))):
            try:
                target = (skill / name).resolve()
                found = target.is_relative_to(skill.resolve()) and target.is_file()
            except (OSError, ValueError):
                found = False
            if not found:
                problems.append(Problem(rel(root, path), f"names {name}, which is not a file of the skill {parts[3]}"))
    return problems


def http_status_once(url: str) -> int:
    request = urllib.request.Request(url, headers={"User-Agent": "agent-plugins-check"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except (urllib.error.URLError, TimeoutError, OSError):
        return 0


def http_status(url: str) -> int:
    status = http_status_once(url)
    for delay in RETRY_DELAYS:
        if status not in RETRIED_STATUSES:
            break
        time.sleep(delay)
        status = http_status_once(url)
    return status


def link_sources(root: Path) -> Iterable[Path]:
    for path in repo_files(root):
        parts = path.relative_to(root).parts
        if parts[0] in {"scripts", ".github"} or "evals" in parts or path.name == "CHANGELOG.md":
            continue
        if path.suffix.lower() in {".md", ".json"}:
            yield path


def check_links(
    root: Path,
    fetch: Callable[[str], int] = http_status,
    pending: dict | None = None,
    today: date | None = None,
    notes: list[str] | None = None,
) -> list[Problem]:
    problems: list[Problem] = []
    pending_file = "scripts/pending-pages.json"
    if pending is None:
        pending = read_object(root / pending_file)
    until = None
    urls: list[str] = []
    error = pending if isinstance(pending, str) else None
    if not isinstance(pending, dict):
        error = error or "top level must be an object"
    else:
        value = pending.get("until")
        try:
            if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                raise ValueError
            until = date.fromisoformat(value)
        except ValueError:
            error = "until must be a date in YYYY-MM-DD form"
        urls = pending.get("urls")
        if not isinstance(urls, list) or not all(
            isinstance(url, str) and PORTAL_LINK.fullmatch(url) for url in urls
        ):
            error = "urls must be a list of portal URLs"
        if "why" in pending and not isinstance(pending["why"], str):
            error = "why must be a string"
    if error:
        problems.append(Problem(pending_file, f"invalid pending pages: {error}"))
        urls = []
    if today is None:
        today = datetime.now(timezone.utc).date()
    if notes is None:
        notes = []
    seen: dict[str, int] = {}
    for path in link_sources(root):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, ValueError) as error:
            problems.append(Problem(rel(root, path), f"cannot be read, links were not checked: {error}"))
            continue
        for raw in sorted(set(PORTAL_LINK.findall(text))):
            url = raw.rstrip(".,;:*|")
            excused = url in urls and set(raw[len(url):]) <= {".", ","}
            if url.rstrip("/") == PORTAL_MCP_ENDPOINT:
                continue
            if url not in seen:
                seen[url] = fetch(url)
                if url in urls:
                    if seen[url] == 200:
                        notes.append(f"{url} is published; remove it from {pending_file}")
                    elif seen[url] == 404 and today < until:
                        notes.append(f"{url} is waiting for publication until {until}")
            status = seen[url]
            if status == 404 and excused and today < until:
                continue
            if status != 200:
                answer = "does not answer" if status == 0 else f"returns {status}"
                if status == 404 and url in urls:
                    answer += f"; page was expected by {until}"
                problems.append(Problem(rel(root, path), f"{url} {answer}"))
    return problems


def compact(value: object) -> str:
    return json.dumps(value, ensure_ascii=False)[:200]


def report_rules(report: dict) -> list[str]:
    """Rules broken according to the report of `claude plugin validate --json`."""
    rules: list[str] = []
    manifest = report.get("manifest") or {}
    for kind in ("errors", "warnings"):
        for item in manifest.get(kind) or []:
            message = item.get("message") if isinstance(item, dict) else item
            rules.append(f"claude plugin validate: {message}")
    directory = report.get("directory") or {}
    for item in (directory.get("findings") or []) + (directory.get("undecided") or []):
        rules.append(f"claude plugin validate, directory checks: {compact(item)}")
    if directory.get("failure") or directory.get("incomplete"):
        rules.append(f"claude plugin validate, directory checks did not finish: {compact(directory.get('failure'))}")

    for kind, entries in (report.get("runs") or {}).items():
        if entries:
            rules.append(f"runs a command on the person's machine ({kind}): {compact(entries)}")
    provides = report.get("provides") or {}
    for kind in ("hooks", "lspServers", "monitors", "bin", "modules", "workflows"):
        if provides.get(kind):
            rules.append(f"{kind} are not allowed in a plugin: {compact(provides[kind])}")
    for kind in ("gatingHooks", "wasm", "modules"):
        if manifest.get(kind):
            rules.append(f"{kind} are not allowed in a plugin: {compact(manifest[kind])}")
    for server in provides.get("mcpServers") or []:
        problem = address_problem(str(server.get("name")), {"type": server.get("type"), "url": server.get("target")})
        if problem:
            rules.append(problem)
    for entry in (report.get("hosts") or {}).get("named") or []:
        if entry.get("host") not in ALLOWED_MCP_HOSTS:
            rules.append(f"connects to {entry.get('host')!r}; allowed hosts: {', '.join(sorted(ALLOWED_MCP_HOSTS))}")

    if not rules and not report.get("success"):
        rules.append("claude plugin validate failed without naming a reason")
    return rules


def check_claude_validate(root: Path) -> list[Problem]:
    if shutil.which("claude") is None:
        return [Problem(".", "Claude Code CLI not found: install it to run `claude plugin validate`")]
    problems: list[Problem] = []
    targets = [(root, ["--strict"])]
    targets += [(plugin, ["--strict", "--profile", "directory"]) for plugin in plugin_dirs(root)]
    for target, flags in targets:
        file = rel(root, target) if target != root else CATALOGS[0]
        try:
            result = subprocess.run(
                ["claude", "plugin", "validate", str(target), *flags, "--json"],
                capture_output=True, text=True, check=False, timeout=VALIDATE_TIMEOUT,
            )
        except subprocess.TimeoutExpired:
            problems.append(Problem(file, f"claude plugin validate did not finish in {VALIDATE_TIMEOUT} seconds"))
            continue
        try:
            report = json.loads(result.stdout)
        except ValueError:
            report = None
        if not isinstance(report, dict):
            detail = " ".join((result.stdout + result.stderr).split())[-300:]
            problems.append(Problem(file, f"claude plugin validate gave no report: {detail}"))
            continue
        problems += [Problem(file, rule) for rule in report_rules(report)]
    return problems


def run(root: Path, offline: bool = False, notes: list[str] | None = None) -> list[Problem]:
    checks = [
        ("manifests", check_manifests),
        ("release versions", check_release_versions),
        ("secrets", check_secrets),
        ("composition", check_composition),
        ("evals", check_evals),
        ("plugin directory", check_directory_plugins),
        ("skills", check_skills),
        ("skill sizes", check_skill_sizes),
        ("editions", check_editions),
        ("repository links", check_repo_links),
        ("skill file names", check_skill_file_names),
    ]
    if not offline:
        checks += [("claude plugin validate", check_claude_validate), ("links", lambda root: check_links(root, notes=notes))]
    problems: list[Problem] = []
    for name, check in checks:
        try:
            problems += check(root)
        except Exception as error:  # one broken check must not hide the results of the others
            problems.append(Problem(".", f"the {name} check stopped with an error: {error!r}"))
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the plugin catalog.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--offline", action="store_true", help="skip the CLI and network checks")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    notes: list[str] = []
    problems = run(root, offline=args.offline, notes=notes)
    for problem in problems:
        print(problem)
    for note in release_notes(root) + notes:
        print(f"Note: {note}", file=sys.stderr)
    if problems:
        print(f"\n{len(problems)} problem(s) found", file=sys.stderr)
        return 1
    print("All checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
