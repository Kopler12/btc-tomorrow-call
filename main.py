#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (2026-12-09) to /output/entry.txt.

Revised after a fresh live check: BTC was $47,061-$47,117 across Kraken,
Coinbase and CoinGecko, down roughly $400 from the $47,543 day high after
failing to hold the breakout the earlier call bet on. The day's range has
widened to $45,846-$47,543, and the rejection at the top plus the drift
lower says the sharpest trade for tomorrow is the fade, not chasing the
ceiling again.

The program itself needs no network at run time: it writes the call that
was committed at revision time.
"""

import os

ENTRY = (
    "BTC got turned away at the $47,543 day high and is sliding toward "
    "$47,100, so tomorrow it fades to $46,500 as sellers defend the "
    "ceiling. Invalid if BTC closes an hour above $47,550."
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
