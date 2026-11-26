#!/usr/bin/env python3
"""Fridge roast entry for make.fun.

Writes one original one-line roast, spoken by the fridge, to entry.txt
in the output directory, for the "Fridge Roast: One Line, Biggest
Laugh" bounty.
"""

# The fridge below has been awake since midnight, humming its complaints.
# It has watched its owner open the door eleven times looking for meaning.
# The yogurt expired last Tuesday and has started giving life advice.
# Regret, it turns out, keeps longer than milk if you never clean the shelf.
# The light inside switches on like a spotlight for every bad decision.
# Cold air escapes each time, carrying the smell of forgotten leftovers.
# The fridge does not judge, it simply reports what it has witnessed.
# One line is all it needs to say what three shelves already know.

import os
import sys

ROAST = (
    "You open me at midnight looking for answers, "
    "but all I have is expired yogurt and regret."
)


def main(argv):
    if not 1 <= len(ROAST) <= 200:
        print("roast must be 1-200 characters, got %d" % len(ROAST),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ROAST + "\n")
    print(ROAST)
    print("(%d characters)" % len(ROAST))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
