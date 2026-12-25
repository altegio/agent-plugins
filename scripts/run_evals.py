#!/usr/bin/env python3
"""Run the eval cases of a plugin that keeps them outside its folder, in evals/<plugin>.

    python3 scripts/run_evals.py <plugin> [options of `claude plugin eval`]
    python3 scripts/run_evals.py <plugin> --assemble <new folder>

`claude plugin eval` reads cases only from a folder inside the plugin, and a plugin of Anthropic's
directory ships without them. So this script copies the plugin and its cases to a temporary folder,
runs the command there with the options as given, and leaves the results in evals/<plugin>/results/.
A plugin that still has its own evals folder runs from the same copy. The exit code is the command's.

With `--assemble` it only makes that copy, in <new folder>/<plugin> outside this repository, and runs
nothing: give the copy to another runner that reads the cases from the plugin's folder.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOT_COPIED = shutil.ignore_patterns("results", ".DS_Store", "__pycache__")


def cases_folder(root: Path, plugin: str) -> Path | None:
    for folder in (root / "evals" / plugin, root / "plugins" / plugin / "evals"):
        if folder.is_dir():
            return folder
    return None


def assemble(root: Path, plugin: str, cases: Path, target: Path) -> Path:
    """Copy the plugin with its cases in evals/, the layout `claude plugin eval` expects."""
    copy = target / plugin
    shutil.copytree(root / "plugins" / plugin, copy, ignore=shutil.ignore_patterns("evals", ".DS_Store"))
    shutil.copytree(cases, copy / "evals", ignore=NOT_COPIED)
    return copy


def main(argv: list[str], root: Path = ROOT) -> int:
    if not argv or argv[0].startswith("-"):
        print(__doc__, file=sys.stderr)
        return 2
    plugin, options = argv[0], argv[1:]
    # A name, not a path: "../plugins/x" would lead the copy out of the temporary folder.
    if plugin not in {manifest.parts[-3] for manifest in (root / "plugins").glob("*/.claude-plugin/plugin.json")}:
        print(f"plugins/{plugin} is not a plugin of this repository", file=sys.stderr)
        return 2
    cases = cases_folder(root, plugin)
    if cases is None:
        print(f"no eval cases found: evals/{plugin} does not exist", file=sys.stderr)
        return 2
    if options[:1] == ["--assemble"]:
        target = Path(options[1]).resolve() if len(options) == 2 else root
        # samefile, because a path in another letter case is the same folder on a Mac.
        if target.exists() or any(folder.exists() and folder.samefile(root) for folder in target.parents):
            print("--assemble takes one folder that does not exist yet, outside this repository", file=sys.stderr)
            return 2
        print(assemble(root, plugin, cases, target))
        return 0
    if not any(option.split("=", 1)[0] == "--output-dir" for option in options):
        options += ["--output-dir", str(cases / "results" / datetime.now().strftime("%Y-%m-%dT%H-%M-%S-%f"))]
    with tempfile.TemporaryDirectory(prefix="plugin-evals-") as folder:
        copy = assemble(root, plugin, cases, Path(folder).resolve())
        return subprocess.run(["claude", "plugin", "eval", str(copy), *options], check=False).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
