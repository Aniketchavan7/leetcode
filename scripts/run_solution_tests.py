#!/usr/bin/env python3
"""Run every solution folder's pytest file, one subprocess per folder.

Each folder ships a module named ``solution``, so a single pytest process
cannot import them all: the first import wins and the remaining folders would
silently be tested against somebody else's code. Running ``pytest`` with the
folder as the working directory keeps the imports isolated.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEST_NAME = "test_solution.py"
SKIP_TOPS = {"0000-templates"}
DETAIL_RE = re.compile(r"^(?:E\s+\w*Error|assert )")


def test_files() -> list[Path]:
    return sorted(
        (path for path in ROOT.glob(f"*/*/{TEST_NAME}") if path.parent.parent.name not in SKIP_TOPS),
        key=lambda path: (path.parent.parent.name, path.parent.name),
    )


def run(path: Path) -> tuple[Path, int, str]:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", TEST_NAME],
        cwd=path.parent,
        capture_output=True,
        text=True,
    )
    detail = ""
    if proc.returncode != 0:
        lines = [line.strip() for line in (proc.stdout + proc.stderr).splitlines() if line.strip()]
        detail = next((line for line in lines if DETAIL_RE.match(line)), "")
        if not detail:
            detail = lines[-1] if lines else "no output"
    return path, proc.returncode, detail[:200]


def main() -> int:
    paths = test_files()
    if not paths:
        print("FAIL: found no test_solution.py files", file=sys.stderr)
        return 1

    workers = min(8, os.cpu_count() or 4)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(run, paths))

    failures = [(path, detail) for path, code, detail in results if code != 0]
    for path, detail in failures:
        print(f"FAIL {path.parent.relative_to(ROOT).as_posix()}: {detail}")

    print(f"\n{len(paths) - len(failures)}/{len(paths)} solution folders passed.")
    if failures:
        print(f"{len(failures)} folder(s) failed.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
