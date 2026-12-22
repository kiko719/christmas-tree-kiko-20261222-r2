#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Entry for the make.fun bounty
u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5
(https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5).

The brief asks for exactly one line, at most 200 characters, written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). The tree speaks
in first person: it lists the night's indignities in one breath — presents
leaning on it, the cat climbing it twice, an empty water bowl — then lands
the complaint with a single turn: it still held the star straight, so the
needles in your socks are not an accident, they are its Christmas card.
That closing image is the joke and the grievance in one.

Standard library only.
"""

import os
import sys

# The gated line, exactly 182 of the 200 allowed characters.
LINE = (
    "All night the presents leaned on me, the cat climbed me twice, "
    "nobody refilled my bowl, and I still held your star straight "
    "— so yes, the needles in your socks are my Christmas card."
)

MAX_CHARS = 200
EXPECTED_CHARS = 182


def validate(line):
    """Return an error message if the line breaks the brief, else None."""
    if not line:
        return "entry line is empty"
    if line != line.strip():
        return "entry must not have leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if len(line) > MAX_CHARS:
        return "entry is %d chars, limit is %d" % (len(line), MAX_CHARS)
    if len(line) != EXPECTED_CHARS:
        return "entry drifted: %d chars, expected %d" % (len(line), EXPECTED_CHARS)
    return None


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    problem = validate(LINE)
    if problem is not None:
        print("invalid entry: " + problem, file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.txt.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp_path, path)
    print("wrote %d/%d chars to %s" % (len(LINE), MAX_CHARS, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
