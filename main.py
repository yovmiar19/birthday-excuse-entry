#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse for Forgetting a Birthday.

Writes exactly one line (max 200 characters) to /output/entry.txt.
"""

import os
import sys

LINE = (
    "I bought you a card in March, signed it, and left it in my glovebox "
    "like a very sincere time capsule."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    payload = LINE.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(payload)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    assert written == payload, "read-back does not match the entry line"
    print(f"wrote {len(LINE)} characters ({len(payload)} bytes) to {OUTPUT_PATH}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
