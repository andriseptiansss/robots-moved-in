#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

The line is one scene with one twist and the punch at the end: a robot
vacuum learns the 7 a.m. route to the kettle and blocks the hallway
until it hears "please" — the punch lands on who collects the manners.
One concrete detail (7 a.m.) anchors the routine.
"""

import os
from pathlib import Path

LINE = (
    "My robot vacuum learned my 7 a.m. route to the kettle and now parks "
    "across the hallway until I say please \u2014 I pay the rent, it "
    "collects the manners."
)

# The gate scores 1 to 240 characters of UTF-8 text.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 240


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line with no surrounding space")
    return text


def main() -> None:
    validate_text(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
