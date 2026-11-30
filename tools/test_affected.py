#!/usr/bin/env python3
"""Run only the tests a change can affect (before a commit; a release runs the full suite). rules.md, V21.

Two parts, both with pytest (-n auto, pytest.ini):
1. pytest-testmon: the tests whose in-process code changed since its last run (.testmondata, git-ignored).
2. Every test file that names a changed file: testmon cannot see code a test runs as a subprocess (the write
   hook, make.py, cl-simulate) nor page, agent and rule files, so a test file that mentions the changed file's
   name or its folder (e.g. "guard_write", "v4.js", "v7-publish", "agents") runs in full.
Changed = uncommitted changes against HEAD plus new files. Exit 1 if any test fails.

Usage:  python3 tools/test_affected.py            (python3 tools/test_affected.py --list: only print the files)
"""
import glob
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERIC = {"plugins", "campaign-lab", "scripts", "tests", "example", "runs", "raw", "companies", "docs", "tools", ""}


def changed():
    git = lambda *a: subprocess.run(["git"] + list(a), cwd=REPO, capture_output=True, text=True).stdout.split()
    return sorted(set(git("diff", "--name-only", "HEAD")) | set(git("ls-files", "--others", "--exclude-standard")))


def tokens(path):
    base = os.path.basename(path)
    out = {base, os.path.splitext(base)[0] if base.endswith(".py") else base}
    parent = os.path.basename(os.path.dirname(path))
    return {t for t in out | {parent} if t not in GENERIC and len(t) > 2}


def named_tests(files):
    tests = sorted(glob.glob(os.path.join(REPO, "tests", "test_*.py")))
    out = {os.path.join(REPO, f) for f in files if f.startswith("tests/test_") and f.endswith(".py")}
    words = set().union(*(tokens(f) for f in files)) if files else set()
    for t in tests:
        text = open(t, encoding="utf-8").read()
        if any(w in text for w in words):
            out.add(t)
    return sorted(p for p in out if os.path.exists(p))


def main(argv):
    files = changed()
    named = named_tests(files)
    if "--list" in argv:
        print("\n".join(os.path.relpath(p, REPO) for p in named))
        return 0
    py = [sys.executable, "-m", "pytest", "-q"]
    codes = [subprocess.run(py + ["--testmon"], cwd=REPO).returncode]
    if named:
        codes.append(subprocess.run(py + ["--testmon-noselect"] + named, cwd=REPO).returncode)
    return 1 if any(c not in (0, 5) for c in codes) else 0  # 5: no test selected


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
