#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes the one-line hotel review, in a cat's voice, to /output/entry.txt.
Standard library only.

The gate accepts UTF-8 text of 1 to 159 characters, not only whitespace,
so the program refuses to write a line outside that range instead of
silently producing an invalid entry.
"""

import os
import sys

ENTRY = (
    "Room service served cold kibble in the wrong bowl, so I told the "
    "manager: 'This is not a hotel. This is a hostage situation.'"
)

MIN_CHARS = 1
MAX_CHARS = 159


def main() -> None:
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print(
            f"entry is {len(ENTRY)} chars, outside the {MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
