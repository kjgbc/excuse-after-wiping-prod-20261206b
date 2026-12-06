#!/usr/bin/env python3
"""make.fun entry: The Excuse You Blurt Out After Wiping Production.

Writes exactly one funny excuse line (at most 140 characters) to
entry.txt, in $MAKEFUN_OUTPUT_DIR when set, otherwise in output/
next to this script. Standard library only, deterministic.
"""

import os
import sys

LINE = "Wait \u2014 that 'Are you sure?' popup was just a suggestion, right?"

MAX_CHARS = 140


def main():
    line = LINE.strip()
    if not line or "\n" in line or len(line) > MAX_CHARS:
        print("entry line failed validation", file=sys.stderr)
        return 1
    encoded = line.encode("utf-8")
    if len(encoded) > MAX_CHARS * 4:
        print("entry line too long in UTF-8 bytes", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Read back and confirm exactly one line went to disk.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != line + "\n":
        print("round-trip check failed", file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
