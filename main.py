#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (2026-12-09) to /output/entry.txt.

The call was set at build time from live spot prices checked across three
public sources (CoinGecko, Coinbase, Kraken): BTC was trading around
$47,478-$47,515, pressed right against the 24h high of $47,535 after
opening the day near $47,400. The range is tight ($47,364-$47,535), so the
sharpest trade for tomorrow is the range-high breakout, not a range bet.

The program itself needs no network at run time: it writes the call that
was committed at build time.
"""

import os

ENTRY = (
    "BTC breaks above $47,535 tomorrow and runs to $48,200 as the "
    "range-high breakout triggers momentum buying and short covering. "
    "Invalid if BTC closes an hour below $47,300."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
