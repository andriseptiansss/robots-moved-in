#!/usr/bin/env python3
"""The Robots Moved In, one-line joke, gate 1-240 chars.

Rewritten 12 Dec: old vacuum/kettle line read too polished. Fridge
ordering stuff nobody asked for is smaller and dumber, in a good way.
Second pass: tacked the 6 cartons on the end, the quantity is the
punch, not the oat milk itself.
"""
import os
from pathlib import Path

JOKE = "my fridge ordered oat milk again. i don't drink oat milk, apparently we do now, 6 cartons"
MAX_LEN = 240


def main() -> None:
    if len(JOKE) > MAX_LEN or not JOKE.strip():
        raise ValueError(len(JOKE))
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(JOKE, encoding="utf-8")
    print(JOKE, len(JOKE))


if __name__ == "__main__":
    main()
