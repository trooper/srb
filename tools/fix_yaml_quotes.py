#!/usr/bin/env python3
"""Double-quote `sr:`, `en:` and `note:` values that plain YAML would misread.

A plain YAML value cannot contain ": " (read as a nested mapping) or " #" (read as a
comment). Rather than remembering that while writing Serbian and English prose, run:

    python3 tools/fix_yaml_quotes.py research/systems/*.yaml research/institutions.yaml glossary.yaml

It only touches single-line values that are not already quoted. Idempotent.
"""
import re
import sys

LINE = re.compile(r'^(\s*(?:-\s+)?(?:sr|en|note|sr_short|en_short): )(?!["\'|>])(.*)$')


def fix(text):
    lines, changed = text.split("\n"), 0
    for i, line in enumerate(lines):
        m = LINE.match(line)
        if m and (": " in m.group(2) or " #" in m.group(2) or m.group(2).endswith(":")):
            value = m.group(2).replace("\\", "\\\\").replace('"', '\\"')
            lines[i] = f'{m.group(1)}"{value}"'
            changed += 1
    return "\n".join(lines), changed


def main(paths):
    for path in paths:
        with open(path, encoding="utf-8") as f:
            text, changed = fix(f.read())
        if changed:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"{path}: quoted {changed} value(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
