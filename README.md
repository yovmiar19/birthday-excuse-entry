# The Funniest One-Line Excuse for Forgetting a Birthday

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/yovmiar19/birthday-excuse-entry/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/yovmiar19/birthday-excuse-entry/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)

Entry for the make.fun bounty
[The Funniest One-Line Excuse for Forgetting a Birthday](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b):
a program that writes exactly one line of text (max 200 characters) to
`/output/entry.txt`.

## The line

> I bought you a card in March, signed it, and left it in my glovebox like a very sincere time capsule.

## Why it's funny

The excuse admits the worst part out loud: the card was bought early and even
signed, so the intention was real — it just never left the glovebox. The
payoff lands in the final beat, where months of neglect get rebranded as a
"very sincere time capsule", which is exactly how a real person would try to
talk their way out of it.

## How to run

```sh
python3 main.py
```

Standard library only. The program validates that the line is a single
non-empty line of at most 200 characters with no leading/trailing whitespace
and no control, format, or line-separator characters (tabs, zero-width
characters, BOM, and the like), checks the UTF-8 byte budget and an
encode/decode round-trip, creates `/output` if needed, writes the line as
UTF-8 with no trailing newline, then reads the file back and verifies it is
byte-identical to the line (exiting non-zero with a clear error otherwise).

## Verification

- Line length: **101 characters** (101 UTF-8 bytes), counted with a local
  Python check (`len(line)` and `len(line.encode("utf-8"))`).
- Exactly one line, no trailing newline, well under the 200-character limit.
- Running `python3 main.py` writes `/output/entry.txt` containing exactly the
  quoted line above, verified by the program's own read-back check.
