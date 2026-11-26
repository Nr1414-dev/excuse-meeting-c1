#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — one-line excuse (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 121 characters, no
trailing newline).
"""

import os

ENTRY = "I organized this meeting, then declined my own invite — if the host won't show up, take this as your permission slip too."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
