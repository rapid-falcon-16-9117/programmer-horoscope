#!/usr/bin/env python3
"""Funniest one-line programmer horoscope: Libra clears 214 reviews.

Writes the chosen one-line horoscope to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt), with a length self-check against the 1-159
character gate of competition u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.
"""

import os
import sys

LINE = (
    "Libra, the stars say you'll clear 214 review requests by Friday, "
    "and the 215th will be your own PR, which you approved at 2 a.m. "
    "without reading it."
)

MIN_CHARS = 1
MAX_CHARS = 159


def main() -> int:
    length = len(LINE)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        print(f"entry length {length} outside gate {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Round-trip check: the bytes on disk must match the line exactly.
    with open(path, "r", encoding="utf-8") as fh:
        on_disk = fh.read()
    if on_disk != LINE:
        print(f"round-trip mismatch in {path}: {on_disk!r} != {LINE!r}", file=sys.stderr)
        return 1
    print(f"wrote {path} ({length} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
