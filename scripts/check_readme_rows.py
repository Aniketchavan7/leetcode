#!/usr/bin/env python3
"""Fail when a solution folder has no row in the README problem tables.

Solutions are filed under range directories (``0001-0100/70-climbing-stairs``)
or ``1001-above``, and every one is supposed to appear in a roadmap table in
``README.md``. New solves land by direct commit, so a missing row is easy to
miss by eye; this check compares the directories on disk with the links in the
tables and fails on either side of the mismatch.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

RANGE_DIR_RE = re.compile(r"^\d{4}-\d{4}$")
PROBLEM_DIR_RE = re.compile(r"^\d+-[a-z0-9-]+$")
RANGE_NAMES = {"1001-above"}
SKIP_DIRS = {"0000-templates", "docs", "scripts", ".github", ".git"}
LINK_RE = re.compile(r"\]\(\./([^)]+)\)")


def is_problem_dir_name(name: str) -> bool:
    """A problem folder name, excluding range folders and ``0000-templates``."""
    return (
        bool(PROBLEM_DIR_RE.match(name))
        and not RANGE_DIR_RE.match(name)
        and name not in RANGE_NAMES
        and name != "0000-templates"
    )


def solution_dirs() -> set[str]:
    """Every solution folder, as ``range/problem`` or ``problem`` for strays."""
    dirs: set[str] = set()
    for child in ROOT.iterdir():
        if not child.is_dir() or child.name in SKIP_DIRS or child.name.startswith("."):
            continue
        if child.name in RANGE_NAMES or RANGE_DIR_RE.match(child.name):
            for problem in child.iterdir():
                if problem.is_dir() and is_problem_dir_name(problem.name):
                    dirs.add(f"{child.name}/{problem.name}")
        elif is_problem_dir_name(child.name):
            dirs.add(child.name)
    return dirs


def is_problem_path(path: str) -> bool:
    parts = path.split("/")
    if len(parts) == 2:
        return (parts[0] in RANGE_NAMES or bool(RANGE_DIR_RE.match(parts[0]))) and is_problem_dir_name(
            parts[1]
        )
    return len(parts) == 1 and is_problem_dir_name(parts[0])


def linked_problem_folders(text: str) -> set[str]:
    """Problem folder paths linked from README table rows."""
    linked: set[str] = set()
    for line in text.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        for target in LINK_RE.findall(line):
            target = target.rstrip("/")
            if is_problem_path(target):
                linked.add(target)
    return linked


def main() -> int:
    dirs = solution_dirs()
    linked = linked_problem_folders(README.read_text(encoding="utf-8"))

    if not dirs or not linked:
        print(
            "FAIL: parsed no solution folders or no README rows — the layout or "
            "table headings may have changed, so this check cannot verify anything.",
            file=sys.stderr,
        )
        return 1

    missing = sorted(dirs - linked)
    stale = sorted(linked - dirs)

    if missing:
        print(f"{len(missing)} solution folder(s) have no README row:", file=sys.stderr)
        for path in missing:
            print(f"  - {path}", file=sys.stderr)
    if stale:
        print(
            f"{len(stale)} README row(s) link a folder that does not exist:",
            file=sys.stderr,
        )
        for path in stale:
            print(f"  - {path}", file=sys.stderr)
    if missing or stale:
        return 1

    print(f"All {len(dirs)} solution folders have a README row.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
