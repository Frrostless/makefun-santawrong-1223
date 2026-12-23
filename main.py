#!/usr/bin/env python3
import os
from pathlib import Path

TITLE = "Trade With Your Brother Before He Opens His"
ENTRY = (
    "Quick, trade with your brother before he opens his — I checked the list "
    "twice, spelled your names once, and the North Pole has no returns "
    "desk, only witnesses."
)


def main() -> None:
    # Santa's voice, one excuse, one sentence.
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(TITLE)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
