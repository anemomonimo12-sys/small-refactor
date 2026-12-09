#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one deadpan commit message to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The commit message: deadpan understatement mining the gap between
# a "small refactor" and 214 touched files, in genuine commit voice.
ENTRY = "refactor: small cleanup; 214 files changed, all of them load-bearing"


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > 140 or "\n" in line:
        raise SystemExit("entry fails the gate: must be 1-140 chars, one line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
