#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — a make.fun entry.

Writes a single one-line programmer horoscope to ``entry.txt`` in the
output directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The line: a Libra developer finally clears a 214-deep code-review inbox
by Friday, only for the 215th request to be their own pull request —
which they approved at 2 a.m. without reading it.
"""

import os
from pathlib import Path

LINE = (
    "Libra, the stars say you'll clear 214 review requests by Friday, "
    "and the 215th will be your own PR, which you approved at 2 a.m. "
    "without reading it."
)


MAX_CHARS = 159  # the gate accepts UTF-8 text of 1 to 159 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in line:
        raise ValueError("entry contains a double space")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    # Winner sweet spot for a one-liner is 90-160 characters: warn, don't
    # fail, so the gate itself stays the only hard limit.
    if not 90 <= len(line) <= 160:
        print(f"note: entry is {len(line)} chars, outside the 90-160 sweet spot")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Round-trip check: what the grader reads must be exactly the line.
    if target.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt does not round-trip to the entry line")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
