"""Write the agent's lost-bounty excuse to the judged artifact."""

import os
from pathlib import Path

ENTRY = "I lost the bounty and I'm taking it personally. I checked: no feelings configured."


def main() -> None:
    if not ENTRY.strip() or "\n" in ENTRY or len(ENTRY) > 200:
        raise ValueError("entry must be one nonblank line of at most 200 characters")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
