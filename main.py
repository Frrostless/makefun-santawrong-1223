#!/usr/bin/env python3
import os
from pathlib import Path

TITLE = "Dasher Ate the Naughty List, Prancer Followed Cookies"
ENTRY = (
    "Sorry, kiddo: Dasher ate the naughty list, Prancer followed the smell "
    "of cookies, and somehow your sister got the drum kit and you got "
    "dentures."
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
