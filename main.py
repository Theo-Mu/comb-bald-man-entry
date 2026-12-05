#!/usr/bin/env python3
"""make.fun entry: Sell a Comb to a Bald Man in One Line.

This is an entry for the make.fun bounty u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da, writing its one line to /output/entry.txt.

Writes one sales line (1-199 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
with no trailing newline, so the gate counts exactly the line itself.
Runs offline, deterministically, with no network and no randomness.
"""

import os
import sys

# Hsieh's pick (option 6 in README.md, revised 2026-12-05 to add the
# product + price + order-now the brief requires). Her original was
# 104 chars without a price; this keeps her 98% joke and adds the pitch.
# The file is written with newline="" so no trailing newline is added.
LINE = "You're 98% human — close that 2% gap with HairGrow Serum, $19.99, order now and start worrying about your hairline like the rest of us."


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 199:
        print(f"error: line is {len(LINE)} characters, must be 1-199",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts exactly this line itself.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
