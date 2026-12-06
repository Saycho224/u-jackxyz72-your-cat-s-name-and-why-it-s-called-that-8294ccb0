#!/usr/bin/env python3
"""Write the one-line cat-name entry to /output/entry.txt.

The competition's gate accepts UTF-8 text of 1 to 280 characters on a
single line. This program holds that line and writes it verbatim.
"""

import os
import sys

ENTRY = "Pickle, because he fell asleep inside the empty pickle jar the day we brought him home, and the name stuck before he did."


def output_dir() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if "\n" in ENTRY or "\r" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line")
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
