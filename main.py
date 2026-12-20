#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse for Forgetting a Birthday.

Writes exactly one line (max 200 characters) to /output/entry.txt.
"""

import os
import sys
import unicodedata

LINE = (
    "I bought you a card in March, signed it, and left it in my glovebox "
    "like a very sincere time capsule."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200
# A UTF-8 character is at most 4 bytes, so a legal entry can never exceed
# this many bytes; checking it catches encoding surprises early.
MAX_BYTES = MAX_CHARS * 4


def validate(line: str) -> bytes:
    """Check the entry against the bounty rules and return its UTF-8 bytes.

    Rejects anything that would make the file ambiguous for a judge reading
    it back: empty or whitespace-only text, leading/trailing whitespace
    (which a naive ``strip()`` on the judge side would silently change),
    line breaks, tabs and other control/format characters, and text over
    the character or byte budget.
    """
    if not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError(
            "entry line must not start or end with whitespace; "
            "the file must contain exactly the line, nothing around it"
        )
    for index, char in enumerate(line):
        category = unicodedata.category(char)
        # Cc = control (tab, newline, NUL, ...), Cf = format (zero-width
        # joiner, BOM, bidi overrides), Zl/Zp = line/paragraph separators.
        # None of these belong in a plain one-line text entry.
        if category in ("Cc", "Cf", "Zl", "Zp"):
            raise ValueError(
                f"entry contains a forbidden {category} character "
                f"U+{ord(char):04X} at position {index}; "
                "the entry must be plain printable text on one line"
            )
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    payload = line.encode("utf-8")
    if len(payload) > MAX_BYTES:
        raise ValueError(
            f"entry encodes to {len(payload)} UTF-8 bytes, "
            f"over the {MAX_BYTES}-byte budget for {MAX_CHARS} characters"
        )
    if payload.decode("utf-8") != line:
        raise ValueError("entry does not survive a UTF-8 encode/decode round-trip")
    return payload


def main() -> int:
    try:
        payload = validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(payload)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != payload:
        print(
            f"error: read-back of {OUTPUT_PATH} ({len(written)} bytes) "
            f"does not match the entry line ({len(payload)} bytes)",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(LINE)} characters ({len(payload)} bytes) to {OUTPUT_PATH}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
