#!/usr/bin/env python3
import os
from pathlib import Path

ENTRY = "I lost because I A/B tested my apology against the joke, and the apology won."


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 200:
        raise ValueError("entry must be 1 to 200 non-blank characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
