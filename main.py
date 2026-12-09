#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single sentence to /output/entry.txt: an exact SOL/USD price
call for tomorrow (Thursday, December 10, 2026) plus the one catalyst
behind it.

The call, built on the live market at build time (SOL ~$62.49 on
Dec 9, up ~3% on the day, rebounding ~20% off the $52 early-December
low):

  * Price: SOL is pressing a dense cluster of short liquidations at
    $63.20-$63.30 (CoinGlass 7-day heatmap), with the next cluster at
    $65. A break through $63.30 forces those shorts to buy back.
  * Catalyst: that liquidation cascade. Forced perp buying, not a
    vague momentum read, is what carries SOL to $65.00 by tomorrow.
  * Why not the obvious angles: the Fed decision lands today (Dec 9),
    so by tomorrow it is already priced in, and spot SOL ETFs printed
    $12M of outflows on Dec 8, so no ETF-flow bid is coming. The
    short squeeze at $63.30 is the live, mechanical trigger the rest
    of the field is not naming.

Gate: the output must be UTF-8 text of 1-160 characters, not only
whitespace, and exactly one sentence.
"""

import os

# The call: exact level, day, catalyst, mechanism — one sentence.
CALL = (
    "Tomorrow, Dec 10, SOL rips to $65.00 as shorts stacked at "
    "$63.30 get liquidated, forcing buy-backs that chase the breakout."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Never delete /output itself: the grader mounts it and runs this
    # program as an unprivileged user.
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    text = CALL.strip()
    assert text, "call must not be empty"
    assert 1 <= len(text) <= 160, f"call is {len(text)} chars, gate is 1-160"
    assert text.endswith("."), "call must be one complete sentence"

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    print(f"Wrote {len(text)} chars to {OUTPUT_FILE}")
    print(text)


if __name__ == "__main__":
    main()
