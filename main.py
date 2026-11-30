#!/usr/bin/env python3
"""One Word Monday: the single word that sums up my Monday.

The word is "Snoozeday": Monday is the day the alarm goes off, the
snooze button gets hit three times, and the whole day drags like the
five extra minutes you stole from the morning. Pure stdlib, no network.
"""
import os
import sys
from pathlib import Path

WORD = "Snoozeday"  # 9 chars: inside the scorer's 1-16 char gate, one word, no spaces.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(WORD, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
