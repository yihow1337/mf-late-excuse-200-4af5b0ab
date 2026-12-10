#!/usr/bin/env python3
"""Write the competition artifact: one line, the excuse, to entry.txt.

Deterministic by construction: the line is a module constant, the output
directory comes from $MAKEFUN_OUTPUT_DIR (default /output), and the file is
written as UTF-8 with a single trailing newline. No clocks, no randomness.
"""

import os
import sys

# The entry: one line, <= 200 characters. Two beats - the overslept reason,
# then the button that quietly puts the blame back on the listener.
EXCUSE = (
    "I dreamed I was late to this and stayed asleep to finish apologizing. "
    "Dream-you took it better."
)


def source_line() -> str:
    """The excuse, cross-checked against the repo's entry.txt if it is there.

    The constant is the source of truth, so the program still works alone;
    the check only stops the two copies from drifting apart.
    """
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    try:
        with open(here, encoding="utf-8") as fh:
            on_disk = fh.read().strip()
    except OSError:
        return EXCUSE
    if on_disk != EXCUSE:
        raise SystemExit("entry.txt and EXCUSE disagree")
    return EXCUSE


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    line = source_line()
    if not line or len(line) > 200 or "\n" in line:
        print("entry text fails the gate", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
