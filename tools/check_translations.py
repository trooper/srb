#!/usr/bin/env python3
"""Flag translations whose master changed after they were translated.

A translated document starts with a marker naming its master and the commit it was
translated from (decisions/0001):

    <!-- translated-from: proposal.sr.md @ 1a2b3c4 -->

The path is relative to the translated file. This script finds every such marker and
reports the translation as stale when the master has commits after that one, or has
uncommitted changes.

    python3 tools/check_translations.py     exit 1 if any translation is stale
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKER = re.compile(r"<!--\s*translated-from:\s*(\S+)\s*@\s*([0-9a-f]{7,40})\s*-->")
SKIP_DIRS = {".git", "build", "node_modules", ".claude"}


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True)


def main():
    problems, checked = [], 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as f:
                head = f.read(2000)
            m = MARKER.search(head)
            if not m:
                continue
            checked += 1
            rel = os.path.relpath(path, ROOT)
            master = os.path.relpath(os.path.normpath(os.path.join(dirpath, m.group(1))), ROOT)
            commit = m.group(2)
            if not os.path.exists(os.path.join(ROOT, master)):
                problems.append(f"{rel}: master {master} does not exist")
                continue
            if git("rev-parse", "--verify", "--quiet", f"{commit}^{{commit}}").returncode != 0:
                problems.append(f"{rel}: commit {commit} not found")
                continue
            later = git("log", "--format=%h %s", f"{commit}..HEAD", "--", master).stdout.strip()
            dirty = git("status", "--porcelain", "--", master).stdout.strip()
            if later or dirty:
                detail = later.replace("\n", "; ") if later else "uncommitted changes"
                problems.append(f"{rel}: {master} changed since {commit} ({detail})")
    for p in problems:
        print("stale: " + p)
    print(f"{checked} translation(s) checked, {len(problems)} stale")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
