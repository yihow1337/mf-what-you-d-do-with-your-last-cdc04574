#!/usr/bin/env python3
"""Write this entry's single line to the competition output directory.

The line lives in entry.txt beside this file, so there is one source of truth
for the text. Nothing here reads the clock, the network or a random seed, so
every run writes the same bytes: the line as one UTF-8 line, no trailing
newline.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 280


def read_entry():
    """Return entry.txt as a single line, collapsing any stray whitespace."""
    with open(SOURCE, encoding="utf-8") as handle:
        return " ".join(handle.read().split())


def main():
    line = read_entry()
    # The sealed gate wants UTF-8 text, 1 to 280 characters, not only space.
    if not line.strip() or len(line) > MAX_CHARS:
        sys.stderr.write("entry.txt fails the gate: %d characters\n" % len(line))
        return 1

    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
