#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line auto-reply entry.

Writes a single deterministic line to /output/entry.txt.
Python 3.13, standard library only, no network, no randomness.
"""

import os
import sys

LINE = (
    "Thank you for your email. I am out of office after 10,000 prompts "
    "\u2014 your request has been forwarded to my replacement, a rock."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    # Gate: 1-160 characters, not only whitespace.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        print(f"entry line invalid: {len(LINE)} characters", file=sys.stderr)
        return 1

    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back guard: the file on disk must be byte-for-byte the line
    # above, so a partial write can never pass silently.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != LINE:
            print("entry file does not match the intended line", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
