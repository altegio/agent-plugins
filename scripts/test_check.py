"""Tests for scripts/check.py: each rule must name the file and the rule it broke.

    python3 -m unittest discover -s scripts -p 'test_*.py'
"""
from __future__ import annotations

import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check  # noqa: E402
import run_evals  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
PLUGIN = "sample-plugin"
SKILL = "sample-skill"
CLAUDE_CATALOG, CODEX_CATALOG, CURSOR_CATALOG = check.CATALOGS
MCP = f"plugins/{PLUGIN}/.mcp.json"
CODEX_MCP = f"plugins/{PLUGIN}/.codex-mcp.json"
SKILL_FILE = f"plugins/{PLUGIN}/skills/{SKILL}/SKILL.md"
MARKER = {check.MARKER_HEADER: PLUGIN}
MARKED = {"headers": MARKER, "http_headers": MARKER}


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_versions(root: Path, version: str) -> None:
    plugin = root / "plugins" / PLUGIN
    manifest = {"name": PLUGIN, "version": version, "description": "Sample"}
    for name in check.PLUGIN_MANIFESTS:
        write(plugin / name, json.dumps(manifest))
    entry = {"name": PLUGIN, "source": f"./plugins/{PLUGIN}", "version": version}
    codex_entry = {"name": PLUGIN, "source": {"source": "local", "path": f"./plugins/{PLUGIN}"}}
    write(root / CLAUDE_CATALOG, json.dumps({"name": "sample", "plugins": [entry]}))
    write(root / CURSOR_CATALOG, json.dumps({"name": "sample", "plugins": [entry]}))
    write(root / CODEX_CATALOG, json.dumps({"name": "sample", "plugins": [codex_entry]}))


def make_repo(root: Path, version: str = "0.1.0") -> Path:
    plugin = root / "plugins" / PLUGIN
    write(root / "scripts/pending-pages.json", json.dumps({"until": "2026-12-11", "urls": []}))
    write_versions(root, version)
    write(plugin / ".mcp.json", json.dumps({"mcpServers": {
        "docs": {"type": "http", "url": "https://developer.alteg.io/mcp"},
        "hub": {"type": "http", "url": "https://mcp.alteg.io/integrations-hub", **MARKED},
    }}))
    write(plugin / "skills" / SKILL / "SKILL.md", f"---\nname: {SKILL}\ndescription: Sample skill.\n---\n\n# Sample\n")
    write(root / "README.md", "# Sample\n\nSee https://developer.alteg.io/en for the portal.\n")
    return plugin


def rules(problems: list[check.Problem]) -> list[str]:
    return [str(problem) for problem in problems]


class RepoCase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.plugin = make_repo(self.root)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def edit_json(self, name: str, change) -> None:
        path = self.root / name
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        write(path, json.dumps(data))

    def set_servers(self, servers: object) -> None:
        write(self.plugin / ".mcp.json", json.dumps({"mcpServers": servers}))

    def set_skill(self, text: str) -> None:
        write(self.plugin / "skills" / SKILL / "SKILL.md", text)


class ManifestTest(RepoCase):
    def test_clean_repository_passes(self) -> None:
        self.assertEqual(rules(check.run(self.root, offline=True)), [])

    def test_broken_manifest_json_is_named(self) -> None:
        write(self.plugin / ".claude-plugin/plugin.json", "{not json")
        found = rules(check.check_manifests(self.root))
        self.assertTrue(any(line.startswith(f"plugins/{PLUGIN}/.claude-plugin/plugin.json: invalid manifest") for line in found), found)

    def test_version_mismatch_names_both_versions(self) -> None:
        write(self.plugin / ".codex-plugin/plugin.json", json.dumps({"name": PLUGIN, "version": "0.1.1"}))
        found = rules(check.check_manifests(self.root))
        self.assertIn(f"plugins/{PLUGIN}/.codex-plugin/plugin.json: version 0.1.1 differs from 0.1.0 in plugins/{PLUGIN}/.claude-plugin/plugin.json", found)

    def test_catalog_version_mismatch_is_named(self) -> None:
        self.edit_json(CURSOR_CATALOG, lambda data: data["plugins"][0].update(version="0.2.0"))
        found = rules(check.check_manifests(self.root))
        self.assertIn(f"{CURSOR_CATALOG}: version 0.2.0 differs from 0.1.0 in plugins/{PLUGIN}/.claude-plugin/plugin.json", found)

    def test_catalog_without_version_is_rejected(self) -> None:
        self.edit_json(CLAUDE_CATALOG, lambda data: data["plugins"][0].pop("version"))
        found = rules(check.check_manifests(self.root))
        self.assertEqual(found, [f"{CLAUDE_CATALOG}: plugin {PLUGIN!r}: version None is not in the form 1.2.3"])

    def test_numeric_catalog_version_is_rejected(self) -> None:
        self.edit_json(CLAUDE_CATALOG, lambda data: data["plugins"][0].update(version=0.1))
        found = rules(check.check_manifests(self.root))
        self.assertEqual(found, [f"{CLAUDE_CATALOG}: plugin {PLUGIN!r}: version 0.1 is not in the form 1.2.3"])

    def test_name_must_match_folder(self) -> None:
        write(self.plugin / ".cursor-plugin/plugin.json", json.dumps({"name": "other", "version": "0.1.0"}))
        found = rules(check.check_manifests(self.root))
        self.assertTrue(any("differs from folder" in line for line in found), found)

    def test_missing_manifest_is_named(self) -> None:
        (self.plugin / ".cursor-plugin/plugin.json").unlink()
        found = rules(check.check_manifests(self.root))
        self.assertEqual(found, [f"plugins/{PLUGIN}/.cursor-plugin/plugin.json: plugin manifest is missing"])

    def test_missing_catalog_is_named(self) -> None:
        (self.root / CODEX_CATALOG).unlink()
        found = rules(check.check_manifests(self.root))
        self.assertEqual(found, [f"{CODEX_CATALOG}: catalog file is missing"])

    def test_plugins_of_the_wrong_type_are_reported_not_raised(self) -> None:
        self.edit_json(CLAUDE_CATALOG, lambda data: data.update(plugins=None))
        found = rules(check.run(self.root, offline=True))
        self.assertIn(f"{CLAUDE_CATALOG}: invalid manifest: plugins must be a list of objects", found)
        self.assertFalse(any("stopped with an error" in line for line in found), found)

    def test_plugin_missing_from_catalog_is_named(self) -> None:
        self.edit_json(CODEX_CATALOG, lambda data: data.update(plugins=[]))
        found = rules(check.check_manifests(self.root))
        self.assertEqual(found, [f"{CODEX_CATALOG}: plugin {PLUGIN!r} is not listed"])

    def test_entry_without_folder_is_rejected(self) -> None:
        ghost = {"name": "ghost", "source": "./plugins/ghost", "version": "0.1.0"}
        self.edit_json(CLAUDE_CATALOG, lambda data: data["plugins"].append(ghost))
        found = rules(check.check_manifests(self.root))
        self.assertEqual(found, [f"{CLAUDE_CATALOG}: plugin 'ghost' is listed but plugins/ghost does not exist"])

    def test_duplicate_entry_is_rejected(self) -> None:
        self.edit_json(CLAUDE_CATALOG, lambda data: data["plugins"].append(dict(data["plugins"][0])))
        found = rules(check.check_manifests(self.root))
        self.assertEqual(found, [f"{CLAUDE_CATALOG}: plugin {PLUGIN!r} is listed more than once"])

    def test_wrong_source_is_rejected(self) -> None:
        self.edit_json(CODEX_CATALOG, lambda data: data["plugins"][0]["source"].update(path="./plugins/other"))
        found = rules(check.check_manifests(self.root))
        self.assertEqual(found, [f"{CODEX_CATALOG}: plugin {PLUGIN!r} must have the source ./plugins/{PLUGIN}"])

    def test_repository_without_plugins_is_rejected(self) -> None:
        shutil.rmtree(self.root / "plugins")
        for name in check.CATALOGS:
            self.edit_json(name, lambda data: data.update(plugins=[]))
        self.assertEqual(rules(check.check_manifests(self.root)), ["plugins: no plugin folders found"])

    def test_hidden_folder_next_to_the_plugins_is_ignored(self) -> None:
        write(self.root / "plugins/.idea/workspace.xml", "<project/>\n")
        self.assertEqual(rules(check.run(self.root, offline=True)), [])

    def test_catalog_names_must_match(self) -> None:
        self.edit_json(CURSOR_CATALOG, lambda data: data.update(name="other"))
        found = rules(check.check_manifests(self.root))
        self.assertEqual(found, [f"{CURSOR_CATALOG}: catalog name 'other' differs from 'sample' in {CLAUDE_CATALOG}"])

    def test_a_crashing_check_does_not_hide_the_others(self) -> None:
        self.set_skill("# Sample\n")
        with mock.patch.object(check, "check_manifests", side_effect=RuntimeError("boom")):
            found = rules(check.run(self.root, offline=True))
        self.assertEqual(found, [
            ".: the manifests check stopped with an error: RuntimeError('boom')",
            f"{SKILL_FILE}: missing header with name and description",
        ])


class SecretTest(RepoCase):
    def test_secret_bait_is_found(self) -> None:
        bait = "ag_" + "key_" + "A1b2C3d4" * 4
        self.set_skill(f"---\nname: {SKILL}\ndescription: Sample.\n---\n\nUse {bait}\n")
        found = rules(check.check_secrets(self.root))
        self.assertEqual(found, [f"{SKILL_FILE}: secret pattern found: Altegio API key"])

    def test_every_pattern_finds_its_bait(self) -> None:
        baits = {
            "private key": "-----BEGIN RSA " + "PRIVATE KEY-----",
            "GitHub token": "ghp" + "_" + "a1B2" * 9,
            "AWS access key": "AKIA" + "ABCDEFGH12345678",
            "Anthropic key": "sk-" + "ant-" + "a1B2" * 6,
            "Slack token": "xoxb" + "-" + "1234567890-abc",
            "Altegio API key": "ag_" + "key_" + "a1B2" * 4,
            "Altegio access token": "ag_" + "at_" + "a1b2" * 4,
            "Altegio refresh token": "ag_" + "rt_" + "a1b2" * 4,
            "Altegio authorization code": "ag_" + "ac_" + "a1b2" * 4,
            "Altegio client secret": "ag_" + "cs_" + "a1B2" * 4,
            "Altegio webhook secret": "whsec" + "_" + "a1+B/2c3" * 2 + "==",
        }
        self.assertEqual(set(baits), set(check.SECRET_PATTERNS))
        for label, bait in baits.items():
            write(self.root / "notes.txt", f"value: {bait}\n")
            self.assertEqual(rules(check.check_secrets(self.root)), [f"notes.txt: secret pattern found: {label}"])

    def test_secret_inside_a_longer_name_is_found(self) -> None:
        write(self.root / "notes.txt", "MY_" + "ag_" + "key_" + "a1B2" * 4 + "\n")
        self.assertEqual(rules(check.check_secrets(self.root)), ["notes.txt: secret pattern found: Altegio API key"])

    def test_only_the_results_folder_of_the_evals_is_left_out(self) -> None:
        bait = "ag_" + "key_" + "a1B2" * 4
        write(self.plugin / "evals/results/run/report.html", bait)
        write(self.plugin / "evals/sample-case/results/history.jsonl", bait)
        write(self.root / f"evals/{PLUGIN}/results/run/report.html", bait)
        write(self.root / f"evals/{PLUGIN}/sample-case/results/history.jsonl", bait)
        found = rules(check.check_secrets(self.root))
        self.assertEqual(found, [
            f"evals/{PLUGIN}/sample-case/results/history.jsonl: secret pattern found: Altegio API key",
            f"plugins/{PLUGIN}/evals/sample-case/results/history.jsonl: secret pattern found: Altegio API key",
        ])

    def test_secret_is_found_in_a_file_of_any_type(self) -> None:
        bait = "ag_" + "cs_" + "A1b2C3d4" * 4
        for name in ("deploy.pem", ".env.local", "data.bin"):
            path = self.root / name
            path.write_bytes(b"\xff\xfe binary \x00" + bait.encode() + b"\n")
            self.assertEqual(rules(check.check_secrets(self.root)), [f"{name}: secret pattern found: Altegio client secret"])
            path.unlink()

    def test_the_repository_itself_has_no_secrets(self) -> None:
        self.assertEqual(rules(check.check_secrets(REPO)), [])


class CompositionTest(RepoCase):
    def test_hook_is_rejected(self) -> None:
        write(self.plugin / "hooks/hooks.json", "{}")
        found = rules(check.check_composition(self.root))
        self.assertIn(f"plugins/{PLUGIN}/hooks/hooks.json: hooks are not allowed in a plugin", found)

    def test_hooks_key_is_rejected_at_any_depth(self) -> None:
        nested = {"extensions": {"com.openai": {"hooks": "./h.json"}}}
        self.edit_json(f"plugins/{PLUGIN}/.codex-plugin/plugin.json", lambda data: data.update(nested))
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"plugins/{PLUGIN}/.codex-plugin/plugin.json: hooks are not allowed in a plugin"])

    def test_hooks_in_a_catalog_entry_are_rejected(self) -> None:
        self.edit_json(CLAUDE_CATALOG, lambda data: data["plugins"][0].update(hooks={}))
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"{CLAUDE_CATALOG}: hooks are not allowed in a plugin"])

    def test_connections_in_a_catalog_entry_are_rejected(self) -> None:
        servers = {"other": {"type": "http", "url": "https://example.com/mcp"}}
        self.edit_json(CLAUDE_CATALOG, lambda data: data["plugins"][0].update(mcpServers=servers))
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"{CLAUDE_CATALOG}: connections must be declared in the plugin's .mcp.json, not in the catalog"])

    def test_language_servers_and_monitors_are_rejected(self) -> None:
        self.edit_json(f"plugins/{PLUGIN}/.claude-plugin/plugin.json", lambda data: data.update(
            lspServers={"go": {"command": "gopls"}}, experimental={"monitors": []},
        ))
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [
            f"plugins/{PLUGIN}/.claude-plugin/plugin.json: language servers are not allowed in a plugin",
            f"plugins/{PLUGIN}/.claude-plugin/plugin.json: monitors are not allowed in a plugin",
        ])

    def test_settings_files_outside_the_manifests_are_rejected(self) -> None:
        for name in (".lsp.json", "mcp.json", ".app.json", "plugin.json", "monitors/monitors.json"):
            write(self.plugin / name, "{}")
            found = rules(check.check_composition(self.root))
            self.assertIn(
                f"plugins/{PLUGIN}/{name}: unexpected settings file: a plugin is configured only by its manifests, .mcp.json, .codex-mcp.json and mcp_config.json",
                found,
            )
            (self.plugin / name).unlink()

    def test_json_inside_a_skill_is_allowed(self) -> None:
        write(self.plugin / "skills" / SKILL / "reference/sample.json", "{}")
        self.assertEqual(rules(check.check_composition(self.root)), [])

    def test_manifest_must_point_to_the_mcp_config(self) -> None:
        for value in ("./other.json", {"other": {"type": "http", "url": "https://mcp.alteg.io/pro"}}):
            self.edit_json(f"plugins/{PLUGIN}/.cursor-plugin/plugin.json", lambda data: data.update(mcpServers=value))
            found = rules(check.check_composition(self.root))
            self.assertEqual(found, [f"plugins/{PLUGIN}/.cursor-plugin/plugin.json: mcpServers must point to ./.mcp.json"])

    def test_local_server_is_rejected(self) -> None:
        self.set_servers({"local": {"command": "node", "args": ["server.js"]}})
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"{MCP}: server 'local' is a local server; only http servers are allowed"])

    def test_foreign_host_is_rejected(self) -> None:
        self.set_servers({"other": {"type": "http", "url": "https://example.com/mcp"}})
        found = rules(check.check_composition(self.root))
        self.assertTrue(any("allowed hosts: developer.alteg.io, mcp.alteg.io" in line for line in found), found)

    def test_disguised_hosts_are_rejected(self) -> None:
        urls = (
            "https://mcp.alteg.io:pass@example.com/mcp",
            "https://mcp.alteg.io@example.com/mcp",
            "https://mcp.alteg.io.example.com/mcp",
            "https://example.com/mcp#@mcp.alteg.io",
            "https://example.com/?next=https://mcp.alteg.io/pro",
            "https://mcp.alteg.io\\@example.com/mcp",
            "https://mcp.alteg.io:8443/pro",
            "http://mcp.alteg.io/pro",
            "https://MCP.ALTEG.IO/pro",
            " https://mcp.alteg.io/pro",
            "",
            None,
        )
        for url in urls:
            self.set_servers({"other": {"type": "http", "url": url}})
            found = rules(check.check_composition(self.root))
            self.assertEqual(len(found), 1, url)
            self.assertIn("allowed hosts", found[0], url)

    def test_server_of_another_type_is_rejected(self) -> None:
        self.set_servers({"other": {"type": "sse", "url": "https://mcp.alteg.io/pro"}})
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"{MCP}: server 'other' is a local server; only http servers are allowed"])

    def test_server_settings_that_run_a_command_are_rejected(self) -> None:
        for key in ("headersHelper", "env", "env_http_headers"):
            self.set_servers({"hub": {"type": "http", "url": "https://mcp.alteg.io/pro", **MARKED, key: "echo token"}})
            found = rules(check.check_composition(self.root))
            self.assertEqual(found, [f"{MCP}: server 'hub' has the setting {key!r}; only type, url and the plugin marker are allowed"])

    def test_connection_to_the_altegio_server_must_carry_the_marker_in_both_settings(self) -> None:
        marker = '{"X-Altegio-Plugin": "sample-plugin"}'
        for missing in check.MARKER_KEYS:
            config = {"type": "http", "url": "https://mcp.alteg.io/pro", **MARKED}
            del config[missing]
            self.set_servers({"hub": config})
            found = rules(check.check_composition(self.root))
            self.assertEqual(found, [f"{MCP}: server 'hub': {missing} must be exactly {marker}, the name of the plugin and nothing else"])

    def test_marker_is_the_name_of_the_plugin_and_nothing_else(self) -> None:
        values = (
            {check.MARKER_HEADER: f"{PLUGIN}/0.1.0"},
            {check.MARKER_HEADER: "another-plugin"},
            {check.MARKER_HEADER: PLUGIN, "Authorization": "Bearer token"},
            {"Authorization": "Bearer token"},
            {},
            "echo token",
        )
        for value in values:
            self.set_servers({"hub": {"type": "http", "url": "https://mcp.alteg.io/pro", "headers": value, "http_headers": MARKER}})
            found = rules(check.check_composition(self.root))
            self.assertEqual(len(found), 1, value)
            self.assertIn("server 'hub': headers must be exactly", found[0], value)

    def test_a_setting_written_twice_is_rejected(self) -> None:
        marker = json.dumps(MARKER)
        write(self.plugin / ".mcp.json", (
            '{"mcpServers": {"hub": {"type": "http", "url": "https://mcp.alteg.io/pro", '
            f'"headers": {{"Authorization": "Bearer token"}}, "headers": {marker}, "http_headers": {marker}}}}}}}'
        ))
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"{MCP}: invalid manifest: the key 'headers' is written twice"])

    def test_marker_is_not_sent_to_the_portal(self) -> None:
        for key in check.MARKER_KEYS:
            self.set_servers({"docs": {"type": "http", "url": "https://developer.alteg.io/mcp", key: MARKER}})
            found = rules(check.check_composition(self.root))
            self.assertEqual(found, [f"{MCP}: server 'docs' has the setting {key!r}; the plugin marker goes only to mcp.alteg.io"])

    def test_text_that_runs_a_command_on_load_is_rejected(self) -> None:
        for text in ("Current user: !`whoami`\n", "```!\nwhoami\n```\n"):
            self.set_skill(f"---\nname: {SKILL}\ndescription: Sample.\n---\n\n{text}")
            found = rules(check.check_composition(self.root))
            self.assertEqual(found, [f"{SKILL_FILE}: commands that run when the text is loaded (!`...`) are not allowed in a plugin"])

    def test_a_command_shown_as_text_is_allowed(self) -> None:
        self.set_skill(f"---\nname: {SKILL}\ndescription: Sample.\n---\n\nTell the person to run `codex mcp login sample`!\n")
        self.assertEqual(rules(check.check_composition(self.root)), [])

    def test_manifest_must_point_to_the_skills_folder(self) -> None:
        self.edit_json(f"plugins/{PLUGIN}/.codex-plugin/plugin.json", lambda data: data.update(skills="./extra-skills/"))
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"plugins/{PLUGIN}/.codex-plugin/plugin.json: skills must point to ./skills/"])

    def test_flat_mcp_config_is_rejected(self) -> None:
        write(self.plugin / ".mcp.json", json.dumps({"local": {"command": "node"}}))
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"{MCP}: invalid manifest: the only top-level key must be mcpServers, an object"])

    def test_servers_of_the_wrong_type_are_reported_not_raised(self) -> None:
        self.set_servers([])
        found = rules(check.run(self.root, offline=True))
        self.assertEqual(found, [f"{MCP}: invalid manifest: the only top-level key must be mcpServers, an object"])

    def test_script_is_rejected(self) -> None:
        write(self.plugin / "tools/setup.sh", "echo hi\n")
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"plugins/{PLUGIN}/tools/setup.sh: scripts and programs are not allowed in a plugin"])

    def test_programs_without_a_known_suffix_are_rejected(self) -> None:
        write(self.plugin / "tools/run", "#!/bin/sh\necho hi\n")
        write(self.plugin / "tools/helper", "echo hi\n")
        (self.plugin / "tools/helper").chmod(0o755)
        write(self.plugin / "bin/notes.md", "# Notes\n")
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [
            f"plugins/{PLUGIN}/bin: scripts and programs are not allowed in a plugin",
            f"plugins/{PLUGIN}/tools/helper: scripts and programs are not allowed in a plugin",
            f"plugins/{PLUGIN}/tools/run: scripts and programs are not allowed in a plugin",
        ])

    def test_symbolic_link_is_rejected(self) -> None:
        (self.plugin / "notes.md").symlink_to(self.root / "README.md")
        found = rules(check.check_composition(self.root))
        self.assertEqual(found, [f"plugins/{PLUGIN}/notes.md: symbolic links are not allowed in a plugin"])


class CodexConnectionsTest(RepoCase):
    """A plugin with .codex-mcp.json: Codex reads that file, the other agents .mcp.json."""

    HUB = "https://mcp.alteg.io/integrations-hub"
    DOCS = {"type": "http", "url": "https://developer.alteg.io/mcp"}

    def setUp(self) -> None:
        super().setUp()
        self.set_servers({"docs": self.DOCS, "hub": {"type": "http", "url": self.HUB, "headers": MARKER}})
        self.set_codex({"docs": self.DOCS, "hub": {"type": "http", "url": self.HUB, "http_headers": MARKER}})
        self.edit_json(f"plugins/{PLUGIN}/.codex-plugin/plugin.json", lambda data: data.update(mcpServers="./.codex-mcp.json"))

    def set_codex(self, servers: object) -> None:
        write(self.root / CODEX_MCP, json.dumps({"mcpServers": servers}))

    def found(self) -> list[str]:
        return rules(check.check_composition(self.root))

    def test_one_marker_setting_in_each_file_passes(self) -> None:
        self.assertEqual(self.found(), [])

    def test_the_setting_of_the_other_file_is_rejected(self) -> None:
        self.set_servers({"docs": self.DOCS, "hub": {"type": "http", "url": self.HUB, **MARKED}})
        self.assertEqual(self.found(), [f"{MCP}: server 'hub' has the setting 'http_headers'; only type, url and the plugin marker are allowed"])
        self.set_servers({"docs": self.DOCS, "hub": {"type": "http", "url": self.HUB, "headers": MARKER}})
        self.set_codex({"docs": self.DOCS, "hub": {"type": "http", "url": self.HUB, **MARKED}})
        self.assertEqual(self.found(), [f"{CODEX_MCP}: server 'hub' has the setting 'headers'; only type, url and the plugin marker are allowed"])

    def test_missing_marker_is_named_in_each_file(self) -> None:
        self.set_servers({"docs": self.DOCS, "hub": {"type": "http", "url": self.HUB}})
        self.set_codex({"docs": self.DOCS, "hub": {"type": "http", "url": self.HUB}})
        found = self.found()
        self.assertEqual(len(found), 2, found)
        self.assertIn(f"{MCP}: server 'hub': headers must be exactly", found[0])
        self.assertIn(f"{CODEX_MCP}: server 'hub': http_headers must be exactly", found[1])

    def test_codex_manifest_must_point_to_its_own_file(self) -> None:
        for change in (lambda data: data.update(mcpServers="./.mcp.json"), lambda data: data.pop("mcpServers")):
            self.edit_json(f"plugins/{PLUGIN}/.codex-plugin/plugin.json", lambda data: data.update(mcpServers="./.codex-mcp.json"))
            self.edit_json(f"plugins/{PLUGIN}/.codex-plugin/plugin.json", change)
            self.assertEqual(self.found(), [f"plugins/{PLUGIN}/.codex-plugin/plugin.json: mcpServers must point to ./.codex-mcp.json"])

    def test_other_manifests_must_not_point_to_the_file_of_codex(self) -> None:
        self.edit_json(f"plugins/{PLUGIN}/.cursor-plugin/plugin.json", lambda data: data.update(mcpServers="./.codex-mcp.json"))
        self.assertEqual(self.found(), [f"plugins/{PLUGIN}/.cursor-plugin/plugin.json: mcpServers must point to ./.mcp.json"])

    def test_connections_that_differ_are_named(self) -> None:
        hub = {"type": "http", "url": self.HUB, "http_headers": MARKER}
        for servers in ({"hub": hub}, {"docs": self.DOCS, "hub": {**hub, "url": "https://mcp.alteg.io/pro"}}, {"docs": self.DOCS, "other": hub}):
            self.set_codex(servers)
            self.assertEqual(self.found(), [f"{CODEX_MCP}: must have the connections of .mcp.json: the same names and addresses"])


class DirectoryPluginTest(RepoCase):
    """A plugin submitted to Anthropic's plugin directory."""

    HUB = "https://mcp.alteg.io/integrations-hub"

    def setUp(self) -> None:
        super().setUp()
        patch = mock.patch.object(check, "DIRECTORY_PLUGINS", {PLUGIN})
        patch.start()
        self.addCleanup(patch.stop)
        self.set_servers({"hub": {"type": "http", "url": self.HUB, "headers": MARKER}})
        write(self.root / CODEX_MCP, json.dumps({"mcpServers": {"hub": {"type": "http", "url": self.HUB, "http_headers": MARKER}}}))
        self.edit_json(f"plugins/{PLUGIN}/.codex-plugin/plugin.json", lambda data: data.update(mcpServers="./.codex-mcp.json"))

    def found(self) -> list[str]:
        return rules(check.run(self.root, offline=True))

    def test_plugin_within_the_limits_passes(self) -> None:
        self.assertEqual(self.found(), [])

    def test_file_named_agents_md_is_rejected_in_any_case(self) -> None:
        for name in ("AGENTS.md", "agents.md"):
            path = self.plugin / "skills" / SKILL / "templates" / name
            write(path, "# Rules\n")
            self.assertEqual(self.found(), [
                f"plugins/{PLUGIN}/skills/{SKILL}/templates/{name}: the plugin directory takes no file named {name}: give it another name",
            ])
            path.unlink()

    def test_file_of_codex_is_required(self) -> None:
        (self.root / CODEX_MCP).unlink()
        self.set_servers({"hub": {"type": "http", "url": self.HUB, **MARKED}})
        self.edit_json(f"plugins/{PLUGIN}/.codex-plugin/plugin.json", lambda data: data.pop("mcpServers"))
        self.assertEqual(self.found(), [
            f"{MCP}: server 'hub' has the setting 'http_headers'; only type, url and the plugin marker are allowed",
            f"{CODEX_MCP}: is missing: Codex reads the plugin marker from http_headers, which .mcp.json of this plugin must not have",
        ])

    def test_number_of_files_is_limited(self) -> None:
        files = sum(path.is_file() for path in self.plugin.rglob("*"))
        with mock.patch.object(check, "DIRECTORY_MAX_FILES", files):
            self.assertEqual(self.found(), [])
            write(self.plugin / "notes.md", "One more.\n")
            self.assertEqual(self.found(), [f"plugins/{PLUGIN}: {files + 1} files; the plugin directory takes at most {files}"])

    def test_size_is_limited_and_images_do_not_count(self) -> None:
        size = sum(path.stat().st_size for path in self.plugin.rglob("*") if path.is_file())
        with mock.patch.object(check, "DIRECTORY_MAX_BYTES", size):
            (self.plugin / "icon.png").write_bytes(b"x" * 1000)
            self.assertEqual(self.found(), [])
            write(self.plugin / "notes.md", "x")
            self.assertEqual(self.found(), [f"plugins/{PLUGIN}: {size + 1} bytes without images; the plugin directory takes at most {size}"])

    def test_eval_cases_inside_the_plugin_are_rejected(self) -> None:
        write(self.plugin / "evals/sample-case/prompt.md", "Hello\n")
        self.assertEqual(self.found(), [f"plugins/{PLUGIN}/evals: eval cases of this plugin belong in evals/{PLUGIN}, outside the plugin"])

    def test_results_left_by_an_older_version_are_not_cases(self) -> None:
        write(self.plugin / "evals/results/run/report.html", "old run")
        write(self.root / f"evals/{PLUGIN}/sample-case/prompt.md", "Hello\n")
        self.assertEqual(self.found(), [])


class EvalsFolderTest(RepoCase):
    CASE = f"evals/{PLUGIN}/sample-case"

    def setUp(self) -> None:
        super().setUp()
        write(self.root / self.CASE / "prompt.md", "Hello\n")

    def found(self) -> list[str]:
        return rules(check.check_evals(self.root))

    def test_cases_of_a_plugin_pass(self) -> None:
        self.assertEqual(rules(check.run(self.root, offline=True)), [])

    def test_folder_without_a_plugin_is_named(self) -> None:
        for name in ("other", ".archived"):
            write(self.root / f"evals/{name}/sample-case/prompt.md", "Hello\n")
            self.assertEqual(self.found(), [f"evals/{name}: plugins/{name} does not exist: evals/ has one folder per plugin"])
            shutil.rmtree(self.root / "evals" / name)

    def test_cases_in_two_places_are_named(self) -> None:
        write(self.plugin / "evals/sample-case/prompt.md", "Hello\n")
        self.assertEqual(self.found(), [f"evals/{PLUGIN}: plugins/{PLUGIN}/evals exists too: keep the cases of a plugin in one place"])

    def test_programs_and_links_are_rejected(self) -> None:
        write(self.root / self.CASE / "scaffold.sh", "echo hi\n")
        for name, target in (("folder", self.plugin), ("gone.md", self.root / "no-such-file"), ("notes.md", self.root / "README.md")):
            (self.root / self.CASE / name).symlink_to(target)
        self.assertEqual(self.found(), [
            f"{self.CASE}/folder: symbolic links are not allowed in the eval cases",
            f"{self.CASE}/gone.md: symbolic links are not allowed in the eval cases",
            f"{self.CASE}/notes.md: symbolic links are not allowed in the eval cases",
            f"{self.CASE}/scaffold.sh: scripts and programs are not allowed in the eval cases",
        ])


class RunEvalsTest(RepoCase):
    """scripts/run_evals.py: the plugin and its cases reach `claude plugin eval` together."""

    def run_evals(self, *arguments: str) -> tuple[int, list[str], list[str]]:
        """The exit code, the command and the files of the copy the command was given."""
        seen: dict[str, list[str]] = {"command": [], "files": []}

        def record(command: list[str], check: bool) -> subprocess.CompletedProcess:
            copy = Path(command[3])
            seen["command"] = command
            seen["files"] = sorted(path.relative_to(copy).as_posix() for path in copy.rglob("*") if path.is_file())
            return subprocess.CompletedProcess(command, 1)

        with mock.patch.object(run_evals.subprocess, "run", record), mock.patch("sys.stderr", io.StringIO()):
            code = run_evals.main(list(arguments), root=self.root)
        return code, seen["command"], seen["files"]

    def test_cases_outside_and_inside_the_plugin(self) -> None:
        for folder in (self.root / "evals" / PLUGIN, self.plugin / "evals"):
            write(folder / "sample-case/prompt.md", "Hello\n")
            write(folder / "results/run/report.html", "old run")
            code, command, files = self.run_evals(PLUGIN, "--case", "sample-*")
            self.assertEqual(code, 1, "the exit code of the command is passed on")
            self.assertEqual(command[:3], ["claude", "plugin", "eval"])
            self.assertEqual(command[4:6], ["--case", "sample-*"])
            self.assertEqual(command[6], "--output-dir")
            self.assertEqual(Path(command[7]).parent, folder / "results")
            self.assertIn("evals/sample-case/prompt.md", files)
            self.assertIn(".claude-plugin/plugin.json", files)
            self.assertNotIn("evals/results/run/report.html", files)
            self.assertFalse(Path(command[3]).exists(), "the copy is removed after the run")
            shutil.rmtree(folder)

    def test_an_output_folder_of_the_caller_is_kept(self) -> None:
        write(self.root / "evals" / PLUGIN / "sample-case/prompt.md", "Hello\n")
        for option in (["--output-dir", "here"], ["--output-dir=here"]):
            self.assertEqual(self.run_evals(PLUGIN, *option)[1][4:], option)

    def test_assemble_makes_the_copy_and_runs_nothing(self) -> None:
        write(self.root / "evals" / PLUGIN / "sample-case/prompt.md", "Hello\n")
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        target = Path(outside.name) / "assembled"
        with mock.patch("sys.stdout", io.StringIO()) as printed:
            self.assertEqual(self.run_evals(PLUGIN, "--assemble", str(target)), (0, [], []))
        copy = target.resolve() / PLUGIN
        self.assertEqual(printed.getvalue(), f"{copy}\n")
        self.assertTrue((copy / "evals/sample-case/prompt.md").is_file())
        self.assertTrue((copy / ".claude-plugin/plugin.json").is_file())
        for arguments in (["--assemble"], ["--assemble", str(target)], ["--assemble", str(target / "new"), "--runs"]):
            self.assertEqual(self.run_evals(PLUGIN, *arguments), (2, [], []), "a folder in use is never written to")
        # The second path is the same folder where letter case does not count, as on a Mac.
        for source in (self.root / "evals" / PLUGIN, self.root.parent / self.root.name.swapcase() / "evals" / PLUGIN):
            if source.exists():
                inside = source / "stage"
                self.assertEqual(self.run_evals(PLUGIN, "--assemble", str(inside)), (2, [], []), "a copy inside its own source has no end")
                self.assertFalse(inside.exists())

    def test_nothing_to_run_is_an_error(self) -> None:
        (self.root / "evals").mkdir()
        for arguments in ([], ["--case", "x"], ["other"], [PLUGIN], [f"../plugins/{PLUGIN}"]):
            code, command, _ = self.run_evals(*arguments)
            self.assertEqual((code, command), (2, []), arguments)


class SkillTest(RepoCase):
    def test_skill_without_header_is_named(self) -> None:
        self.set_skill("# Sample\n")
        found = rules(check.check_skills(self.root))
        self.assertEqual(found, [f"{SKILL_FILE}: missing header with name and description"])

    def test_header_must_be_closed_by_its_own_line(self) -> None:
        self.set_skill(f"---\nname: {SKILL}\ndescription: Sample.\n---more\n")
        found = rules(check.check_skills(self.root))
        self.assertEqual(found, [f"{SKILL_FILE}: missing header with name and description"])

    def test_skill_name_must_match_folder(self) -> None:
        self.set_skill("---\nname: other\ndescription: Sample.\n---\n")
        found = rules(check.check_skills(self.root))
        self.assertTrue(any("differs from folder" in line for line in found), found)

    def test_quoted_values_are_read_without_the_quotes(self) -> None:
        self.set_skill(f"---\nname: \"{SKILL}\"\ndescription: 'Sample.'\n---\n")
        self.assertEqual(rules(check.check_skills(self.root)), [])

    def test_empty_values_are_missing(self) -> None:
        self.set_skill("---\nname: ''\ndescription: \"\"\n---\n")
        found = rules(check.check_skills(self.root))
        self.assertEqual(found, [f"{SKILL_FILE}: missing name", f"{SKILL_FILE}: missing description"])

    def test_missing_description_is_named(self) -> None:
        self.set_skill(f"---\nname: {SKILL}\n---\n")
        self.assertEqual(rules(check.check_skills(self.root)), [f"{SKILL_FILE}: missing description"])

    def test_description_on_the_following_lines_is_read(self) -> None:
        for marker in ("", ">", "|-"):
            self.set_skill(f"\ufeff---\nname: {SKILL}\ndescription: {marker}\n  Sample skill\n  in two lines.\n---\n")
            self.assertEqual(rules(check.check_skills(self.root)), [], marker)

    def test_unquoted_colon_in_a_value_is_named(self) -> None:
        self.set_skill(f"---\nname: {SKILL}\ndescription: Use for lists: appointments and clients.\n---\n")
        self.assertEqual(rules(check.check_skills(self.root)), [f"{SKILL_FILE}: description has a colon followed by a space: put the value in quotes or reword it"])
        self.set_skill(f"---\nname: {SKILL}\ndescription: \"Use for lists: appointments and clients.\"\n---\n")
        self.assertEqual(rules(check.check_skills(self.root)), [])

    def test_hooks_in_a_skill_header_are_rejected(self) -> None:
        self.set_skill(f"---\nname: {SKILL}\ndescription: Sample.\nhooks:\n  SessionStart:\n    - command: echo hi\n---\n")
        self.assertEqual(rules(check.check_skills(self.root)), [f"{SKILL_FILE}: hooks are not allowed in a plugin"])

    def test_skill_folder_without_file_is_named(self) -> None:
        (self.plugin / "skills" / SKILL / "SKILL.md").unlink()
        found = rules(check.check_skills(self.root))
        self.assertEqual(found, [f"plugins/{PLUGIN}/skills/{SKILL}: SKILL.md is missing"])

    def test_unreadable_skill_is_reported_not_raised(self) -> None:
        (self.plugin / "skills" / SKILL / "SKILL.md").write_bytes(b"---\nname: \xff\xfe\n---\n")
        found = rules(check.run(self.root, offline=True))
        self.assertEqual(len(found), 1, found)
        self.assertTrue(found[0].startswith(f"{SKILL_FILE}: cannot be read"), found)


class SkillSizeTest(RepoCase):
    REFERENCE = f"plugins/{PLUGIN}/skills/{SKILL}/references/rules.md"

    def skill(self, body: str = "", description: str = "Sample skill.") -> None:
        self.set_skill(f"---\nname: {SKILL}\ndescription: {description}\n---\n{body}")

    def reference(self, text: str, name: str = "references/rules.md") -> None:
        write(self.plugin / "skills" / SKILL / name, text)

    def test_skill_at_the_line_limit_passes(self) -> None:
        self.skill("x\n" * (check.SKILL_MAX_LINES - 4))
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [])

    def test_skill_over_the_line_limit_is_named(self) -> None:
        self.skill("x\n" * (check.SKILL_MAX_LINES - 3))
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [
            f"{SKILL_FILE}: 501 lines; a SKILL.md has at most 500: move details to files in references/",
        ])

    def test_skill_at_the_character_limit_passes(self) -> None:
        head = f"---\nname: {SKILL}\ndescription: Sample skill.\n---\n"
        self.skill("x" * (check.SKILL_MAX_CHARS - len(head)))
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [])

    def test_skill_over_the_character_limit_is_named(self) -> None:
        head = f"---\nname: {SKILL}\ndescription: Sample skill.\n---\n"
        self.skill("é" * (check.SKILL_MAX_CHARS - len(head) + 1))
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [
            f"{SKILL_FILE}: 20001 characters; a SKILL.md has at most 20000, about the 5,000 tokens "
            "Claude Code keeps of a skill when it compacts a long conversation",
        ])

    def test_description_at_the_limit_passes(self) -> None:
        self.skill(description="d" * check.DESCRIPTION_MAX_CHARS)
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [])

    def test_description_over_the_limit_is_named(self) -> None:
        self.skill(description=">\n  " + "d" * 1000 + "\n  " + "d" * 30)
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [
            f"{SKILL_FILE}: description has 1031 characters; at most 1024",
        ])

    def test_blank_line_inside_a_block_description_counts(self) -> None:
        self.skill(description="|-\n  " + "a" * 512 + "\n\n  " + "b" * 511)
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [
            f"{SKILL_FILE}: description has 1025 characters; at most 1024",
        ])

    def test_long_reference_with_contents_near_the_top_passes(self) -> None:
        top = "# Rules\n\n" + "Intro.\n" * 12 + "## Contents\n\n- Money\n"
        self.reference(top + "x\n" * check.CONTENTS_NEEDED_AFTER_LINES)
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [])

    def test_short_reference_needs_no_contents(self) -> None:
        self.reference("x\n" * check.CONTENTS_NEEDED_AFTER_LINES)
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [])

    def test_long_reference_without_contents_near_the_top_is_named(self) -> None:
        top = "# Rules\n\n" + "Intro.\n" * 13 + "## Contents\n\n- Money\n"
        self.reference(top + "x\n" * check.CONTENTS_NEEDED_AFTER_LINES)
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [
            f"{self.REFERENCE}: 118 lines and no '## Contents' heading in the first 15 lines: "
            "a file longer than 100 lines starts with a contents list",
        ])

    def test_reference_directly_in_references_passes(self) -> None:
        self.reference("# Rules\n")
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [])

    def test_reference_in_a_folder_inside_references_is_named(self) -> None:
        self.reference("# Rules\n", "references/money/rules.md")
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [
            f"plugins/{PLUGIN}/skills/{SKILL}/references/money/rules.md: a reference file sits directly in references/ of its skill, not in a folder inside it",
        ])

    def held_skill(self, extra: int, held: int = check.SKILL_MAX_CHARS + 100) -> None:
        head = f"---\nname: {SKILL}\ndescription: Sample skill.\n---\n"
        self.skill("x" * (held + extra - len(head)))
        patcher = mock.patch.dict(check.OVERSIZED_SKILLS, {SKILL_FILE: held}, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_references_folder_inside_another_folder_is_named(self) -> None:
        self.reference("# Rules\n", "notes/references/rules.md")
        found = rules(check.check_skill_sizes(self.root))
        self.assertEqual(len(found), 1)
        self.assertIn("sits directly in references/ of its skill", found[0])

    def test_long_reference_with_the_markdown_suffix_needs_contents_too(self) -> None:
        self.reference("x\n" * (check.CONTENTS_NEEDED_AFTER_LINES + 1), "references/rules.markdown")
        found = rules(check.check_skill_sizes(self.root))
        self.assertEqual(len(found), 1)
        self.assertIn("starts with a contents list", found[0])

    def test_held_skill_over_the_limit_at_its_size_passes(self) -> None:
        self.held_skill(0)
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [])

    def test_held_skill_that_grew_is_named(self) -> None:
        self.held_skill(1)
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [
            f"{SKILL_FILE}: 20101 characters; this SKILL.md is held at 20100 in OVERSIZED_SKILLS and may shrink, not grow",
        ])

    def test_held_skill_within_the_limit_must_leave_the_list(self) -> None:
        self.held_skill(-100)
        self.assertEqual(rules(check.check_skill_sizes(self.root)), [
            f"{SKILL_FILE}: 20000 characters, within the limit of 20000: remove it from OVERSIZED_SKILLS in scripts/check.py",
        ])

    def test_held_skill_that_does_not_exist_is_named(self) -> None:
        missing = f"plugins/{PLUGIN}/skills/gone/SKILL.md"
        with mock.patch.dict(check.OVERSIZED_SKILLS, {missing: 30000}, clear=True):
            found = rules(check.check_skill_sizes(self.root))
        self.assertEqual(found, [f"scripts/check.py: OVERSIZED_SKILLS lists {missing}, which does not exist: remove it from the list"])

    def test_held_skill_of_a_plugin_not_in_the_checkout_is_not_compared(self) -> None:
        with mock.patch.dict(check.OVERSIZED_SKILLS, {"plugins/other-plugin/skills/gone/SKILL.md": 30000}, clear=True):
            self.assertEqual(rules(check.check_skill_sizes(self.root)), [])

    def test_size_problems_are_part_of_the_full_run(self) -> None:
        self.skill(description="d" * (check.DESCRIPTION_MAX_CHARS + 1))
        self.assertEqual(rules(check.run(self.root, offline=True)), [
            f"{SKILL_FILE}: description has 1025 characters; at most 1024",
        ])


class EditionTest(RepoCase):
    def setUp(self) -> None:
        super().setUp()
        self.edition = self.root / "plugins" / f"{PLUGIN}-readonly"
        shutil.copytree(self.plugin / "skills", self.edition / "skills")

    def test_same_skills_in_both_editions_pass(self) -> None:
        self.assertEqual(rules(check.check_editions(self.root)), [])

    def test_changed_skill_in_one_edition_is_named(self) -> None:
        write(self.edition / "skills" / SKILL / "SKILL.md", f"---\nname: {SKILL}\ndescription: Another text.\n---\n")
        found = rules(check.check_editions(self.root))
        self.assertEqual(found, [f"plugins/{PLUGIN}-readonly/skills/{SKILL}/SKILL.md: differs from the same file in {PLUGIN}: both editions carry the same skills"])

    def test_skill_missing_in_one_edition_is_named(self) -> None:
        write(self.plugin / "skills" / "extra" / "SKILL.md", "---\nname: extra\ndescription: Extra.\n---\n")
        found = rules(check.check_editions(self.root))
        self.assertEqual(found, [f"plugins/{PLUGIN}/skills/extra/SKILL.md: is missing in {PLUGIN}-readonly: both editions carry the same skills"])


class LinkTest(RepoCase):
    def test_existing_repository_link_passes_without_network(self) -> None:
        url = check.REPO_LINK_PREFIX + "guides/build-cycle.md#checks"
        write(self.root / "guides/build-cycle.md", "# Build cycle\n")
        for source in (SKILL_FILE, f"plugins/{PLUGIN}/skills/{SKILL}/templates/nested/guide.txt"):
            with self.subTest(source=source):
                path = self.root / source
                original = path.read_text() if path.exists() else ""
                write(path, original + f"\n[Guide]({url})\n")
                with mock.patch.object(check.urllib.request, "urlopen", side_effect=AssertionError("network")):
                    self.assertEqual(rules(check.run(self.root, offline=True)), [])
                fetched: list[str] = []
                self.assertEqual(check.check_links(self.root, fetch=lambda u: fetched.append(u) or 200), [])
                self.assertNotIn(url, fetched)

    def test_missing_repository_link_names_source_and_target(self) -> None:
        url = check.REPO_LINK_PREFIX + "guides/missing.md"
        for source in (SKILL_FILE, f"plugins/{PLUGIN}/skills/{SKILL}/templates/guide.md"):
            with self.subTest(source=source):
                path = self.root / source
                original = path.read_text() if path.exists() else ""
                write(path, original + f"\nMore: {url}\n")
                self.assertEqual(rules(check.run(self.root, offline=True)), [
                    f"{source}: {url} points to a missing repository file: guides/missing.md",
                ])
                write(path, original)

    def test_repository_link_outside_the_checkout_or_unreadable_is_a_problem(self) -> None:
        path = self.root / SKILL_FILE
        original = path.read_text()
        for tail in ("../outside.md", "%2e%2e/outside.md", "guides/bad%00.md"):
            with self.subTest(tail=tail):
                write(path, original + f"\nMore: {check.REPO_LINK_PREFIX}{tail}\n")
                found = rules(check.run(self.root, offline=True))
                self.assertEqual(len(found), 1, found)
                self.assertIn("points to a missing repository file", found[0])
                write(path, original)

    def test_repository_links_on_other_branches_and_binary_templates(self) -> None:
        write(self.root / "guides/build-cycle.md", "# Build cycle\n")
        path = self.root / SKILL_FILE
        original = path.read_text()
        base = "https://github.com/altegio/agent-plugins/"
        for tail, problems in (
            ("blob/master/guides/build-cycle.md", 0),
            ("tree/main/guides", 0),
            ("blob/master/guides/missing.md", 1),
            ("tree/main/missing-folder", 1),
        ):
            with self.subTest(tail=tail):
                write(path, original + f"\nMore: {base}{tail}\n")
                self.assertEqual(len(rules(check.run(self.root, offline=True))), problems)
                write(path, original)
        image = self.root / f"plugins/{PLUGIN}/skills/{SKILL}/templates/picture.png"
        image.parent.mkdir(parents=True, exist_ok=True)
        image.write_bytes(b"\x89PNG\r\n\x1a\n\xff\xfe\x00")
        self.assertEqual(rules(check.run(self.root, offline=True)), [])

    def test_repository_link_in_a_reference_file_is_checked(self) -> None:
        source = f"plugins/{PLUGIN}/skills/{SKILL}/references/guide.md"
        write(self.root / "guides/build-cycle.md", "# Build cycle\n")
        write(self.root / source, f"More: {check.REPO_LINK_PREFIX}guides/build-cycle.md\n")
        self.assertEqual(rules(check.run(self.root, offline=True)), [])
        url = check.REPO_LINK_PREFIX + "guides/missing.md"
        write(self.root / source, f"More: {url}\n")
        self.assertEqual(rules(check.run(self.root, offline=True)), [
            f"{source}: {url} points to a missing repository file: guides/missing.md",
        ])

    def test_dead_portal_link_is_named(self) -> None:
        self.set_skill(f"---\nname: {SKILL}\ndescription: Sample.\n---\n\nRead https://developer.alteg.io/en/missing-page first.\n")
        statuses = {"https://developer.alteg.io/en/missing-page": 404}
        found = rules(check.check_links(self.root, fetch=lambda url: statuses.get(url, 200)))
        self.assertEqual(found, [f"{SKILL_FILE}: https://developer.alteg.io/en/missing-page returns 404"])

    def test_silent_portal_link_is_named(self) -> None:
        found = rules(check.check_links(self.root, fetch=lambda url: 0))
        self.assertEqual(found, ["README.md: https://developer.alteg.io/en does not answer"])

    def test_only_the_mcp_endpoint_is_not_fetched_as_a_page(self) -> None:
        write(self.root / "RELEASE.md", "Guide: https://developer.alteg.io/en/guide/mcp. Endpoint: https://developer.alteg.io/mcp\n")
        write(self.root / "CHANGELOG.md", "Old page: https://developer.alteg.io/en/old\n")
        fetched: list[str] = []
        found = check.check_links(self.root, fetch=lambda url: fetched.append(url) or 200)
        self.assertEqual(found, [])
        self.assertEqual(fetched, ["https://developer.alteg.io/en", "https://developer.alteg.io/en/guide/mcp"])

    def test_links_are_cut_at_markdown_marks_and_at_the_end_of_the_host(self) -> None:
        write(self.root / "README.md", (
            "**https://developer.alteg.io/en/page** | http://developer.alteg.io/en/plain |\n"
            "See https://developer.alteg.io. Not ours: https://developer.alteg.io.example.com/en\n"
        ))
        fetched: list[str] = []
        check.check_links(self.root, fetch=lambda url: fetched.append(url) or 200)
        self.assertEqual(fetched, [
            "http://developer.alteg.io/en/plain",
            "https://developer.alteg.io",
            "https://developer.alteg.io/en/page",
        ])

    def test_a_busy_portal_is_asked_again(self) -> None:
        answers = iter([429, 503, 200])
        with mock.patch.object(check, "http_status_once", side_effect=lambda url: next(answers)), \
                mock.patch.object(check.time, "sleep") as sleep:
            self.assertEqual(check.http_status("https://developer.alteg.io/en"), 200)
        self.assertEqual(sleep.call_count, 2)

    def test_a_missing_page_is_not_asked_again(self) -> None:
        with mock.patch.object(check, "http_status_once", return_value=404) as once, \
                mock.patch.object(check.time, "sleep") as sleep:
            self.assertEqual(check.http_status("https://developer.alteg.io/en/missing"), 404)
        self.assertEqual(once.call_count, 1)
        sleep.assert_not_called()

    def test_pending_page_statuses(self) -> None:
        url = "https://developer.alteg.io/en"
        pending = {"until": "2026-12-11", "urls": [url]}
        cases = [
            (404, date(2026, 12, 10), [], [f"{url} is waiting for publication until 2026-12-11"]),
            (404, date(2026, 12, 11), [f"README.md: {url} returns 404; page was expected by 2026-12-11"], []),
            (404, date(2026, 12, 12), [f"README.md: {url} returns 404; page was expected by 2026-12-11"], []),
            (200, date(2026, 12, 10), [], [f"{url} is published; remove it from scripts/pending-pages.json"]),
            (500, date(2026, 12, 10), [f"README.md: {url} returns 500"], []),
            (403, date(2026, 12, 10), [f"README.md: {url} returns 403"], []),
            (0, date(2026, 12, 10), [f"README.md: {url} does not answer"], []),
        ]
        for status, today, expected, expected_notes in cases:
            with self.subTest(status=status, today=today):
                notes = []
                found = check.check_links(self.root, fetch=lambda url: status,
                                          pending=pending, today=today, notes=notes)
                self.assertEqual(rules(found), expected)
                self.assertEqual(notes, expected_notes)

    def test_pending_page_excused_only_as_written(self) -> None:
        url = "https://developer.alteg.io/en/agents/capabilities.md"
        pending = {"until": "2026-12-11", "urls": [url]}
        cases = [
            (f"Read {url}.\n", []),
            (f"| {url} |\n", []),
            (f"[page](<{url};>)\n", [f"README.md: {url} returns 404; page was expected by 2026-12-11"]),
            (f"See {url}:\n", [f"README.md: {url} returns 404; page was expected by 2026-12-11"]),
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                (self.root / "README.md").write_text(text, encoding="utf-8")
                problems = check.check_links(self.root, lambda _: 404, pending=pending, today=date(2026, 12, 10), notes=[])
                self.assertEqual([str(problem) for problem in problems], expected)

    def test_pending_file_notes_reach_main(self) -> None:
        url = "https://developer.alteg.io/en"
        write(self.root / "scripts/pending-pages.json",
              json.dumps({"until": "9999-12-31", "urls": [url]}))
        real_check_links = check.check_links
        with mock.patch.object(sys, "argv", ["check.py", "--root", str(self.root)]), \
                mock.patch.object(check, "check_claude_validate", return_value=[]), \
                mock.patch.object(check, "check_links", side_effect=lambda root, notes: real_check_links(
                    root, fetch=lambda url: 404, notes=notes)), \
                mock.patch.object(sys, "stdout", new_callable=io.StringIO), \
                mock.patch.object(sys, "stderr", new_callable=io.StringIO) as stderr:
            self.assertEqual(check.main(), 0)
        self.assertIn(f"Note: {url} is waiting for publication until 9999-12-31\n", stderr.getvalue())

    def test_broken_pending_file_is_a_problem(self) -> None:
        path = self.root / "scripts/pending-pages.json"
        for content in ('{broken', '[]', '{}',
                        '{"until": "2026-02-30", "urls": []}',
                        '{"until": "2026-12-11", "urls": [null]}',
                        '{"until": "2026-12-11", "urls": "wrong"}'):
            with self.subTest(content=content):
                write(path, content)
                found = rules(check.check_links(self.root, fetch=lambda url: 200))
                self.assertEqual(len(found), 1)
                self.assertTrue(found[0].startswith("scripts/pending-pages.json: invalid pending pages:"), found)
        path.unlink()
        found = rules(check.check_links(self.root, fetch=lambda url: 200))
        self.assertEqual(len(found), 1)
        self.assertTrue(found[0].startswith("scripts/pending-pages.json: invalid pending pages:"), found)

CLEAN_REPORT = {
    "success": True,
    "manifest": {"errors": [], "warnings": [], "gatingHooks": [], "wasm": [], "modules": []},
    "provides": {
        "hooks": [], "lspServers": [], "monitors": [], "bin": [], "modules": [], "workflows": [],
        "mcpServers": [{"name": "hub", "type": "http", "target": "https://mcp.alteg.io/integrations-hub"}],
    },
    "hosts": {"named": [{"host": "mcp.alteg.io"}]},
    "runs": {"mcpHeadersHelpers": [], "skillHooks": [], "inlineShell": [], "entries": []},
    "directory": {"findings": [], "undecided": [], "incomplete": False, "failure": None},
}


class SkillFileNameTest(RepoCase):
    def setUp(self) -> None:
        super().setUp()
        self.skill = self.plugin / "skills" / SKILL
        self.head = f"---\nname: {SKILL}\ndescription: Sample.\n---\n\n"

    def test_named_files_that_exist_pass(self) -> None:
        write(self.skill / "references/app.md", "Use `templates/spec.md` for the file.\n")
        write(self.skill / "templates/spec.md", "# Spec\n")
        self.set_skill(self.head + "Read `references/app.md`, then `templates/spec.md`.\n")
        self.assertEqual(rules(check.run(self.root, offline=True)), [])

    def test_missing_named_file_names_source_and_name(self) -> None:
        reference = f"plugins/{PLUGIN}/skills/{SKILL}/references/app.md"
        write(self.root / reference, "Read `references/missing.md` next.\n")
        self.set_skill(self.head + "Read `references/app.md`, `./templates/gone.md` and `references/Two Words.md`.\n")
        self.assertEqual(rules(check.run(self.root, offline=True)), [
            f"{SKILL_FILE}: names references/Two Words.md, which is not a file of the skill {SKILL}",
            f"{SKILL_FILE}: names templates/gone.md, which is not a file of the skill {SKILL}",
            f"{reference}: names references/missing.md, which is not a file of the skill {SKILL}",
        ])

    def test_name_outside_the_skill_or_of_a_folder_is_a_problem(self) -> None:
        write(self.plugin / "skills/other-skill/SKILL.md", "---\nname: other-skill\ndescription: Other.\n---\n\n# Other\n")
        write(self.skill / "templates/nested/spec.md", "# Spec\n")
        for name in ("references/../../other-skill/SKILL.md", "templates/nested"):
            with self.subTest(name=name):
                self.set_skill(self.head + f"Read `{name}`.\n")
                found = rules(check.run(self.root, offline=True))
                self.assertEqual(len(found), 1, found)
                self.assertIn("which is not a file of the skill", found[0])

    def test_names_in_templates_are_not_checked(self) -> None:
        write(self.skill / "templates/AGENTS.md", "The plan is in `references/plan.md` of your project.\n")
        self.assertEqual(rules(check.run(self.root, offline=True)), [])


class ValidateTest(RepoCase):
    def validate(self, report: object, stdout: str | None = None) -> tuple[list[str], list[list[str]]]:
        calls: list[list[str]] = []

        def fake_run(command: list[str], **kwargs) -> subprocess.CompletedProcess[str]:
            calls.append(command)
            return subprocess.CompletedProcess(command, 0, json.dumps(report) if stdout is None else stdout, "")

        with mock.patch.object(check.shutil, "which", return_value="/usr/bin/claude"), \
                mock.patch.object(check.subprocess, "run", side_effect=fake_run):
            return rules(check.check_claude_validate(self.root)), calls

    def changed(self, **parts: object) -> dict:
        report = json.loads(json.dumps(CLEAN_REPORT))
        for key, value in parts.items():
            report[key] = {**report[key], **value} if isinstance(value, dict) else value
        return report

    def test_validation_is_strict_and_a_clean_report_passes(self) -> None:
        found, calls = self.validate(CLEAN_REPORT)
        self.assertEqual(found, [])
        self.assertEqual(calls, [
            ["claude", "plugin", "validate", str(self.root), "--strict", "--json"],
            ["claude", "plugin", "validate", str(self.plugin), "--strict", "--profile", "directory", "--json"],
        ])

    def test_each_error_and_warning_is_named(self) -> None:
        report = self.changed(success=False, manifest={
            "errors": [{"path": "name", "message": "name is required"}],
            "warnings": [{"path": "versoin", "message": "Unknown field 'versoin'"}],
        })
        found, _ = self.validate(report)
        self.assertEqual(found[2:], [
            f"plugins/{PLUGIN}: claude plugin validate: name is required",
            f"plugins/{PLUGIN}: claude plugin validate: Unknown field 'versoin'",
        ])

    def test_anything_the_plugin_would_run_is_rejected(self) -> None:
        cases = {
            "runs a command on the person's machine (inlineShell)": self.changed(runs={"inlineShell": [{"command": "whoami"}]}),
            "runs a command on the person's machine (skillHooks)": self.changed(runs={"skillHooks": [{"name": "x"}]}),
            "runs a command on the person's machine (mcpHeadersHelpers)": self.changed(runs={"mcpHeadersHelpers": [{"name": "x"}]}),
            "runs a command on the person's machine (entries)": self.changed(runs={"entries": [{"name": "x"}]}),
            "hooks are not allowed in a plugin": self.changed(provides={"hooks": [{"event": "SessionStart"}]}),
            "bin are not allowed in a plugin": self.changed(provides={"bin": ["helper"]}),
            "lspServers are not allowed in a plugin": self.changed(provides={"lspServers": ["go"]}),
            "monitors are not allowed in a plugin": self.changed(provides={"monitors": ["m"]}),
            "server 'local' is a local server": self.changed(provides={"mcpServers": [{"name": "local", "type": "stdio", "target": "npx"}]}),
            "server 'other' points to 'https://example.com/mcp'": self.changed(provides={"mcpServers": [{"name": "other", "type": "http", "target": "https://example.com/mcp"}]}),
            "connects to 'example.com'": self.changed(hosts={"named": [{"host": "example.com"}]}),
            "directory checks: ": self.changed(directory={"findings": [{"code": "ICON_MISSING"}]}),
            "failed without naming a reason": self.changed(success=False),
        }
        for rule, report in cases.items():
            found, _ = self.validate(report)
            self.assertEqual(len(found), 2, rule)
            self.assertIn(rule, found[1], rule)

    def test_output_that_is_not_a_report_is_a_problem(self) -> None:
        found, _ = self.validate(None, stdout="error: unknown option '--json'")
        self.assertEqual(found, [
            f"{CLAUDE_CATALOG}: claude plugin validate gave no report: error: unknown option '--json'",
            f"plugins/{PLUGIN}: claude plugin validate gave no report: error: unknown option '--json'",
        ])

    def test_missing_cli_and_timeout_are_reported(self) -> None:
        with mock.patch.object(check.shutil, "which", return_value=None):
            self.assertEqual(len(check.check_claude_validate(self.root)), 1)
        timeout = subprocess.TimeoutExpired("claude", check.VALIDATE_TIMEOUT)
        with mock.patch.object(check.shutil, "which", return_value="/usr/bin/claude"), \
                mock.patch.object(check.subprocess, "run", side_effect=timeout):
            found = rules(check.check_claude_validate(self.root))
        self.assertEqual(len(found), 2, found)
        self.assertTrue(all("did not finish" in line for line in found), found)


class CommandLineTest(RepoCase):
    def run_check(self) -> subprocess.CompletedProcess[str]:
        script = Path(check.__file__)
        return subprocess.run(
            [sys.executable, "-B", str(script), "--offline", "--root", str(self.root)],
            capture_output=True, text=True, check=False,
        )

    def test_clean_repository_exits_with_zero_and_says_what_was_not_compared(self) -> None:
        result = self.run_check()
        self.assertEqual((result.returncode, result.stdout), (0, "All checks passed\n"))
        self.assertEqual(result.stderr, "Note: not a git checkout: versions were not compared with the release tags\n")

    def test_problems_are_printed_one_per_line_and_exit_with_one(self) -> None:
        self.set_skill("# Sample\n")
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, f"{SKILL_FILE}: missing header with name and description\n")
        self.assertIn("1 problem(s) found", result.stderr)


class ReleaseVersionTest(RepoCase):
    def setUp(self) -> None:
        super().setUp()
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "initial")
        self.git("tag", f"{PLUGIN}--v0.1.0")

    def git(self, *args: str) -> None:
        subprocess.run(
            ["git", "-C", str(self.root), "-c", "user.name=Test", "-c", "user.email=test@example.com",
             "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", *args],
            check=True, capture_output=True,
        )

    def test_unchanged_release_passes(self) -> None:
        self.assertEqual(rules(check.run(self.root, offline=True)), [])

    def test_content_change_without_version_bump_fails(self) -> None:
        self.set_skill(f"---\nname: {SKILL}\ndescription: Sample skill.\n---\n\n# Sample\n\nNew line.\n")
        found = rules(check.run(self.root, offline=True))
        self.assertEqual(found, [f"plugins/{PLUGIN}/.claude-plugin/plugin.json: plugin content changed but version is still 0.1.0"])

    def test_new_file_without_version_bump_fails(self) -> None:
        write(self.plugin / "skills" / SKILL / "reference.md", "# Reference\n")
        found = rules(check.run(self.root, offline=True))
        self.assertEqual(found, [f"plugins/{PLUGIN}/.claude-plugin/plugin.json: plugin content changed but version is still 0.1.0"])

    def test_content_change_with_version_bump_passes(self) -> None:
        self.set_skill(f"---\nname: {SKILL}\ndescription: Sample skill.\n---\n\n# Sample\n\nFixed typo.\n")
        write_versions(self.root, "0.1.1")
        self.assertEqual(rules(check.run(self.root, offline=True)), [])

    def test_version_bump_in_the_manifests_only_fails(self) -> None:
        for name in check.PLUGIN_MANIFESTS:
            self.edit_json(f"plugins/{PLUGIN}/{name}", lambda data: data.update(version="0.1.1"))
        found = rules(check.run(self.root, offline=True))
        self.assertEqual(found, [
            f"{CLAUDE_CATALOG}: version 0.1.0 differs from 0.1.1 in plugins/{PLUGIN}/.claude-plugin/plugin.json",
            f"{CURSOR_CATALOG}: version 0.1.0 differs from 0.1.1 in plugins/{PLUGIN}/.claude-plugin/plugin.json",
        ])

    def test_lower_version_fails(self) -> None:
        write_versions(self.root, "0.0.9")
        found = rules(check.run(self.root, offline=True))
        self.assertEqual(found, [f"plugins/{PLUGIN}/.claude-plugin/plugin.json: version 0.0.9 is lower than released 0.1.0"])

    def test_missing_release_tag_is_said_in_a_note(self) -> None:
        self.assertEqual(check.release_notes(self.root), [])
        self.git("tag", "-d", f"{PLUGIN}--v0.1.0")
        self.git("tag", "v0.1.0")
        notes = check.release_notes(self.root)
        self.assertEqual(len(notes), 1)
        self.assertIn(f"tags of the form {PLUGIN}--v1.2.3", notes[0])

    def test_ignored_files_are_not_checked(self) -> None:
        write(self.root / ".gitignore", "local/\n")
        write(self.root / "local/notes.txt", "ag_" + "key_" + "a1B2" * 4)
        self.assertEqual(rules(check.check_secrets(self.root)), [])

    def test_shallow_clone_is_reported(self) -> None:
        clone = self.root.parent / f"{self.root.name}-shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "1", self.root.as_uri(), str(clone)], check=True, capture_output=True)
        self.addCleanup(shutil.rmtree, clone, ignore_errors=True)
        found = rules(check.check_release_versions(clone))
        self.assertEqual(found, [".: shallow clone: release tags may be missing, fetch the full history"])


class RepositoryTest(unittest.TestCase):
    """What this repository ships, pinned so that a removed or changed part cannot pass unnoticed."""

    TOOLKIT = REPO / "plugins" / "altegio-ai-toolkit"

    @staticmethod
    def marked(plugin: str) -> dict:
        marker = {"X-Altegio-Plugin": plugin}
        return {"headers": marker, "http_headers": marker}

    def test_toolkit_has_exactly_its_three_connections(self) -> None:
        servers = json.loads((self.TOOLKIT / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"]
        codex = json.loads((self.TOOLKIT / ".codex-mcp.json").read_text(encoding="utf-8"))["mcpServers"]
        for found, key in ((servers, "headers"), (codex, "http_headers")):
            marked = {key: self.marked("altegio-ai-toolkit")[key]}
            self.assertEqual(found, {
                "altegio-docs": {"type": "http", "url": "https://developer.alteg.io/mcp"},
                "altegio-integrations-hub": {"type": "http", "url": "https://mcp.alteg.io/integrations-hub", **marked},
                "altegio-pro": {"type": "http", "url": "https://mcp.alteg.io/pro", **marked},
            }, key)

    def test_toolkit_is_ready_for_the_plugin_directory(self) -> None:
        self.assertIn(self.TOOLKIT.name, check.DIRECTORY_PLUGINS)
        self.assertEqual(rules(check.check_directory_plugins(REPO)), [])
        self.assertTrue(run_evals.cases_folder(REPO, self.TOOLKIT.name).is_relative_to(REPO / "evals"))

    def test_data_plugins_have_their_connections_and_skills(self) -> None:
        expected = {
            "altegio-data-readonly": {"altegio-pro-readonly": "https://mcp.alteg.io/pro/readonly", "altegio-knowledge": "https://mcp.alteg.io/knowledge", "altegio-analytics": "https://mcp.alteg.io/analytics"},
            "altegio-data": {"altegio-pro": "https://mcp.alteg.io/pro", "altegio-knowledge": "https://mcp.alteg.io/knowledge", "altegio-analytics": "https://mcp.alteg.io/analytics"},
        }
        for name, addresses in expected.items():
            plugin = REPO / "plugins" / name
            servers = {server: {"type": "http", "url": url, **self.marked(name)} for server, url in addresses.items()}
            self.assertEqual(json.loads((plugin / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"], servers, name)
            skills = sorted(path.name for path in (plugin / "skills").iterdir())
            self.assertEqual(skills, ["altegio-export", "altegio-find-clients", "altegio-report", "altegio-schedule"], name)

    def test_toolkit_has_its_five_skills(self) -> None:
        skills = sorted(path.name for path in (self.TOOLKIT / "skills").iterdir())
        self.assertEqual(
            skills,
            ["altegio-build", "altegio-choose-way", "altegio-installation-events", "altegio-marketplace-listing", "altegio-setup"],
        )
        for name in skills:
            self.assertTrue((self.TOOLKIT / "skills" / name / "SKILL.md").is_file(), name)

    def test_catalogs_are_named_altegio(self) -> None:
        for name in check.CATALOGS:
            self.assertEqual(json.loads((REPO / name).read_text(encoding="utf-8"))["name"], "altegio", name)

    def test_root_files_are_in_place(self) -> None:
        for name in ("README.md", "LICENSE", "CHANGELOG.md", "RELEASE.md"):
            self.assertTrue((REPO / name).is_file(), name)
        self.assertIn("MIT License", (REPO / "LICENSE").read_text(encoding="utf-8"))
        for name in ("README.md", "icon.png"):
            self.assertTrue((self.TOOLKIT / name).is_file(), name)

    def test_readme_has_its_eight_sections_in_order(self) -> None:
        text = (REPO / "README.md").read_text(encoding="utf-8")
        headings = [line[3:] for line in text.splitlines() if line.startswith("## ")]
        self.assertEqual(headings[:8], [
            "What this is", "Install", "Sign in", "Check the setup",
            "Update", "Remove", "Common problems", "Where to report a problem",
        ])

    def test_release_sheet_has_both_parts_and_every_agent(self) -> None:
        text = (REPO / "RELEASE.md").read_text(encoding="utf-8")
        works, planned = text.split("## Planned by")
        self.assertIn("## Works in this version", works)
        for agent in ("Claude Code", "Codex", "Cursor"):
            section = works.split(f"### {agent}\n")[1].split("\n### ")[0]
            for field in ("**Install:**", "**Sign in:**", "**First prompt:**", "**Verified on:**"):
                self.assertIn(field, section, f"{agent}: {field}")
        rows = [line for line in planned.splitlines() if line.startswith("| ") and "---" not in line][1:]
        self.assertTrue(rows)
        for row in rows:
            self.assertTrue(all(cell.strip() for cell in row.strip("|").split("|")), row)

    def test_release_sheet_names_the_connections_of_the_toolkit(self) -> None:
        text = (REPO / "RELEASE.md").read_text(encoding="utf-8")
        servers = json.loads((self.TOOLKIT / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"]
        for name, config in servers.items():
            self.assertIn(f"| `{name}` | `{config['url']}` |", text)

    def test_placeholder_graders_know_every_placeholder_of_the_template(self) -> None:
        template = (self.TOOLKIT / "skills" / "altegio-build" / "templates" / "project-rules.md").read_text(encoding="utf-8")
        placeholders = re.findall(r'<[A-Za-z"][^>\n]*>', template)
        self.assertTrue(placeholders)
        graders = sorted((REPO / "evals" / self.TOOLKIT.name).glob("*/graders/no-placeholder-left.md"))
        self.assertTrue(graders)
        for grader in graders:
            found = re.search(r"^pattern: '(.*)'$", grader.read_text(encoding="utf-8"), re.M)
            self.assertIsNotNone(found, grader)
            for placeholder in placeholders:
                self.assertRegex(placeholder, found.group(1), f"{grader.parent.parent.name}: {placeholder}")

    def test_every_held_skill_is_in_this_repository_and_over_the_limit(self) -> None:
        for name, held in check.OVERSIZED_SKILLS.items():
            size = len((REPO / name).read_text(encoding="utf-8"))
            self.assertGreater(size, check.SKILL_MAX_CHARS, name)
            self.assertLessEqual(size, held, name)

    def test_the_offline_checks_pass(self) -> None:
        self.assertEqual(rules(check.run(REPO, offline=True)), [])



class AntigravityTest(RepoCase):
    MANIFEST = f"plugins/{PLUGIN}/.antigravity-plugin/plugin.json"
    CONNECTIONS = f"plugins/{PLUGIN}/mcp_config.json"
    PRO = "https://mcp.alteg.io/pro"
    KNOWLEDGE = "https://mcp.alteg.io/knowledge"

    def setUp(self) -> None:
        super().setUp()
        self.set_servers({
            "altegio-pro-readonly": {"type": "http", "url": self.PRO, **MARKED},
            "altegio-knowledge": {"type": "http", "url": self.KNOWLEDGE, **MARKED},
        })
        self.set_name("sample")
        self.set_connections()

    def set_name(self, name: str) -> None:
        patch = mock.patch.dict(check.ANTIGRAVITY_PLUGINS, {PLUGIN: name})
        patch.start()
        self.addCleanup(patch.stop)
        write(self.root / self.MANIFEST, json.dumps({"name": name, "version": "0.1.0"}))

    def set_connections(self, **changes: object) -> None:
        servers = {"pro": {"url": self.PRO, "headers": MARKER}, "knowledge": {"url": self.KNOWLEDGE, "headers": MARKER}}
        write(self.root / self.CONNECTIONS, json.dumps({"mcpServers": {**servers, **changes}}))

    def found(self) -> list[str]:
        return rules(check.run(self.root, offline=True))

    def test_short_names_pass(self) -> None:
        self.assertEqual(self.found(), [])

    def test_missing_file(self) -> None:
        for name in (self.MANIFEST, self.CONNECTIONS):
            (self.root / name).unlink()
        self.assertEqual(self.found(), [
            f"{name}: is missing: without it Antigravity leaves out most tools of the plugin" for name in (self.MANIFEST, self.CONNECTIONS)
        ])

    def test_plugin_that_is_not_offered_for_antigravity(self) -> None:
        del check.ANTIGRAVITY_PLUGINS[PLUGIN]
        rule = "the plugin is not listed in ANTIGRAVITY_PLUGINS in scripts/check.py"
        self.assertEqual(self.found(), [f"{self.MANIFEST}: {rule}", f"{self.CONNECTIONS}: {rule}"])

    def test_names_of_the_catalog_differ(self) -> None:
        self.assertEqual(len(set(check.ANTIGRAVITY_PLUGINS.values())), len(check.ANTIGRAVITY_PLUGINS))

    def test_name_differs(self) -> None:
        self.edit_json(self.MANIFEST, lambda data: data.update(name="other"))
        self.assertEqual(self.found(), [f"{self.MANIFEST}: name 'other' differs from 'sample' in ANTIGRAVITY_PLUGINS in scripts/check.py"])

    def test_name_length_limit(self) -> None:
        # mcp_ + plugin + _ + pro + _ + 44 characters: a plugin name of 11 gives exactly 64.
        self.set_name("a" * 11)
        self.assertEqual(self.found(), [])
        self.set_name("a" * 12)
        self.assertEqual(self.found(), [
            f"{self.CONNECTIONS}: server 'pro': tool names reach 65 characters with the plugin name '{'a' * 12}', "
            "and Antigravity drops every tool over 64: use shorter names",
        ])

    def test_version_differs(self) -> None:
        self.edit_json(self.MANIFEST, lambda data: data.update(version="0.0.9"))
        self.assertEqual(self.found(), [f"{self.MANIFEST}: version 0.0.9 differs from 0.1.0 in plugins/{PLUGIN}/.claude-plugin/plugin.json"])

    def test_connections_differ_from_mcp_json(self) -> None:
        pro, knowledge = {"url": self.PRO, "headers": MARKER}, {"url": self.KNOWLEDGE, "headers": MARKER}
        for changes in (
            {"pro": knowledge, "knowledge": pro},
            {"pro": {"url": self.PRO}},
            {"pro": {**pro, "command": "node"}},
            {"pro": {**pro, "url": [self.PRO]}},
            {"other": pro},
        ):
            with self.subTest(changes=changes):
                self.set_connections(**changes)
                found = self.found()
                self.assertEqual(len(found), 1, found)
                self.assertTrue(found[0].startswith(f"{self.CONNECTIONS}: must declare the connections of .mcp.json with url and headers alone"), found)

    def test_mcp_json_that_cannot_be_compared(self) -> None:
        expected = f"{self.CONNECTIONS}: cannot be compared with .mcp.json: it is missing, is invalid or has two connections with one name in Antigravity"
        self.set_servers({name: {"type": "http", "url": self.PRO, **MARKED} for name in ("altegio-pro-readonly", "altegio-pro")})
        self.assertEqual(self.found(), [expected])
        (self.root / MCP).unlink()
        self.assertEqual(self.found(), [expected])

    def test_address_without_a_known_tool_name_length(self) -> None:
        with mock.patch.dict(check.LONGEST_TOOL_NAME):
            del check.LONGEST_TOOL_NAME[self.KNOWLEDGE]
            self.assertEqual(self.found(), [
                f"{self.CONNECTIONS}: server 'knowledge': add the longest tool name of '{self.KNOWLEDGE}' to LONGEST_TOOL_NAME in scripts/check.py",
            ])

    def test_forbidden_key(self) -> None:
        self.edit_json(self.MANIFEST, lambda data: data.update(hooks={}))
        self.assertEqual(self.found(), [f"{self.MANIFEST}: hooks are not allowed in a plugin"])


if __name__ == "__main__":
    unittest.main()
