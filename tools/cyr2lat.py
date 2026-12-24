#!/usr/bin/env python3
"""Transliterate Serbian Cyrillic to Serbian Latin (gajica).

Cyrillic is the master script in this repo (decisions/0001). Cyrillic to Latin is
one-to-one, so it is safe to generate. Latin text already in the input (URLs, brand
names, code) passes through unchanged.

    cyr2lat.py FILE.sr.md              print the Latin version to stdout
    cyr2lat.py FILE.sr.md -o OUT.md    write it to OUT.md
    cyr2lat.py --check                 run the built-in self-test
"""
import argparse
import sys

SINGLE = {
    "А": "A", "Б": "B", "В": "V", "Г": "G", "Д": "D", "Ђ": "Đ", "Е": "E", "Ж": "Ž",
    "З": "Z", "И": "I", "Ј": "J", "К": "K", "Л": "L", "М": "M", "Н": "N", "О": "O",
    "П": "P", "Р": "R", "С": "S", "Т": "T", "Ћ": "Ć", "У": "U", "Ф": "F", "Х": "H",
    "Ц": "C", "Ч": "Č", "Ш": "Š",
}
# Letters that become two Latin letters. Title case unless the word is in capitals.
DOUBLE = {"Љ": "Lj", "Њ": "Nj", "Џ": "Dž"}


def _is_upper_context(text, i):
    """True if the capital at text[i] sits in an all-capitals word (ЉУБАВ, not Љубав)."""
    for j in (i + 1, i - 1):
        if 0 <= j < len(text) and text[j].isalpha():
            return text[j].isupper()
    return False  # a lone capital letter: write it in title case


def to_latin(text):
    out = []
    for i, ch in enumerate(text):
        if ch in SINGLE:
            out.append(SINGLE[ch])
        elif ch.upper() in SINGLE:  # lower-case Cyrillic
            out.append(SINGLE[ch.upper()].lower())
        elif ch in DOUBLE:
            latin = DOUBLE[ch]
            out.append(latin.upper() if _is_upper_context(text, i) else latin)
        elif ch.upper() in DOUBLE:
            out.append(DOUBLE[ch.upper()].lower())
        else:
            out.append(ch)
    return "".join(out)


def _self_test():
    cases = {
        "Државна дигитална служба": "Državna digitalna služba",
        "Љубав, Њива, Џеп": "Ljubav, Njiva, Džep",
        "ЉУБАВ ЊИВА ЏЕП": "LJUBAV NJIVA DŽEP",
        "еУправа, еЗУП и ЦРОСО": "eUprava, eZUP i CROSO",
        "Comtrade System Integration (3,83 милиона евра)": "Comtrade System Integration (3,83 miliona evra)",
        "ђак ћуфта чачак шешир жаба": "đak ćufta čačak šešir žaba",
        "[извор](https://ite.gov.rs/a)": "[izvor](https://ite.gov.rs/a)",
    }
    failed = 0
    for cyr, want in cases.items():
        got = to_latin(cyr)
        if got != want:
            failed += 1
            print(f"FAIL {cyr!r}: got {got!r}, want {want!r}")
    print("ok" if not failed else f"{failed} failed")
    return 1 if failed else 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", nargs="?")
    p.add_argument("-o", "--output")
    p.add_argument("--check", action="store_true", help="run the self-test")
    args = p.parse_args()
    if args.check:
        return _self_test()
    if not args.file:
        p.error("give a FILE or --check")
    with open(args.file, encoding="utf-8") as f:
        latin = to_latin(f.read())
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(latin)
    else:
        sys.stdout.write(latin)
    return 0


if __name__ == "__main__":
    sys.exit(main())
