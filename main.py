#!/usr/bin/env python3
"""Funniest one-line excuse your printer gave for jamming again.

Stdlib only. Drafted 14 candidates (thesis-defense cyan, divorce papers
next to wedding invitations, Canon promotion, Chairman Meow flyers,
Karen's scrapbook, HOA bylaws, ...). Winner: the Harvard grant line --
error code, page, tray, exact time and noon deadline, printer first
person, punchline last ('only one here with a deadline').
Runner-up: page 19 of 20 before the thesis defense, nobody brought cyan.
"""
import os
import sys

LINE = (
    "Error 13.20: I ate page 7 from Tray 2 at 11:58 because your "
    "40-page Harvard grant was due at noon, and I refuse to be the "
    "only one here with a deadline."
)


def main() -> None:
    # Gate: 1-160 chars, one line, no quotes around the whole line.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and not LINE.startswith('"')
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
