#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one four-line original game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (first 30 seconds), Why replay.
Stdlib only. Sources resolve from this file's own directory.
"""

import os
import sys

PITCH = (
    "The Moving Mailman\n"
    "You deliver letters in a town where the houses walk away at dawn.\n"
    "You memorize three addresses, chase the blue house down the lane, "
    "and slip the letter through its door before it wanders off.\n"
    "Each morning the streets shuffle and one letter in your bag has no "
    "address at all, so you keep delivering until you find the person waiting for it.\n"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(PITCH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
