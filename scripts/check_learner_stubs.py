"""Confirm unfinished learner stubs still fail their tests."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGETS = [
    *sorted((ROOT / "modules").glob("*/exercises")),
    *sorted((ROOT / "projects").glob("*/starter")),
]


def main() -> int:
    failures = []
    for target in TARGETS:
        tests = list(target.glob("test_*.py"))
        if not tests:
            failures.append(f"{target}: no tests")
            continue
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", str(target)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0:
            failures.append(f"{target}: expected failing tests, but they passed\n{proc.stdout}")
        else:
            print(f"OK unfinished: {target.relative_to(ROOT)}")
    if failures:
        print("\n".join(failures))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
