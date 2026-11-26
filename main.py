#!/usr/bin/env python3
"""Rejected Olympic Sports entry: writes one funny single-line sport to entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The entry is a single line.
"""
import os
import sys

ENTRY = "The 10,000m in a revolving door: athletes run for six hours and finish exactly where they started, and the judges call it a photo finish."

def main():
    text = ENTRY
    if not 1 <= len(text) <= 200:
        sys.exit(f"gate fail: entry is {len(text)} chars, must be 1-200")
    if not text.strip():
        sys.exit("gate fail: entry is only whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("gate fail: entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")

if __name__ == "__main__":
    main()
