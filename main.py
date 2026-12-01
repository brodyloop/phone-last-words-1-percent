#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty entry.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 200 characters,
not only white space.
"""

import os
import sys

MAX_CHARS = 200
MIN_CHARS = 1

LINE = (
    "If anyone asks, I died doing what I loved: overheating "
    "in your back pocket during a four-hour call."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # The line must be a single line of 1-200 non-blank characters.
    text = LINE.strip()
    if len(text) < MIN_CHARS:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry line is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Round-trip check: what landed on disk must match byte for byte,
    # and must decode back as the same UTF-8 text.
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != text.encode("utf-8"):
        print("error: round-trip mismatch", file=sys.stderr)
        return 1
    if on_disk.decode("utf-8") != text:
        print("error: round-trip text mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
