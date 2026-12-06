#!/usr/bin/env python3
"""Emit the bounty one-liner: rhyme-sort words piped in on stdin.

The one-liner sorts every word it reads by its reversed spelling, so
words that rhyme end up next to each other. This script prints the line
and saves it to /output/entry.txt.
"""

from pathlib import Path

ENTRY = r"print(*sorted(open(0).read().split(), key=lambda w: (w[::-1], w)), sep='\n')"

OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"


def save_entry() -> None:
    """Write the one-liner plus a trailing newline to the output file."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    if not 1 <= len(ENTRY) <= 500:
        raise ValueError("entry line must be 1-500 characters")
    print(ENTRY)
    save_entry()


if __name__ == "__main__":
    main()
