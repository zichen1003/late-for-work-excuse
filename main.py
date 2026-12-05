#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original excuse for being late to work to
/output/entry.txt -- exactly one line, 1-120 characters, UTF-8.

The line is a fixed, hand-written string: the program is deterministic
(two runs produce byte-identical output) and needs no input, network or
environment beyond the output directory.
"""

import os

# The excuse. Said straight-faced at the office door: it names the
# lateness, lands one absurd escalation (a household robot taking its
# owner hostage over housework), and carries one concrete detail.
EXCUSE = (
    "Sorry I'm late \u2014 my robot vacuum held me hostage in the hallway "
    "until I agreed to mop the floor myself."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the one line, so the
    # gate counts only the line itself (well under its 120-char cap).
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
