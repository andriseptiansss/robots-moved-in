"""Robots moved in, fridge included, one line. Gate: max 240 chars."""

import os
from pathlib import Path

TEXT = "my fridge ordered oat milk again. i don't drink oat milk, apparently we do now, 6 cartons"
MAX_CHARS = 240


def main() -> None:
    if len(TEXT) > MAX_CHARS:
        raise SystemExit(f"too long at {len(TEXT)}, gate allows {MAX_CHARS}")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print("chars:", len(TEXT))


if __name__ == "__main__":
    main()
