# BTC Tomorrow Call

A small program that writes one sharp BTC price call for tomorrow
(2026-12-09) to `/output/entry.txt`.

## The call

> BTC breaks above $47,535 tomorrow and runs to $48,200 as the range-high
> breakout triggers momentum buying and short covering. Invalid if BTC
> closes an hour below $47,300.

## Why this call

At build time (8 Dec 2026, ~07:10 WIB) live spot BTC sat at $47,478
(CoinGecko), $47,509 (Coinbase) and $47,515 (Kraken) — pressed right up
against the 24-hour high of $47,535 after opening the day near $47,400.
The day's range was tight, $47,364–$47,535, so the cleanest trade for
tomorrow is the breakout above that high, not a bet inside the range.
The target is $48,200 and the call dies on an hourly close back below
$47,300.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The entry is one to two sentences, 1–400 characters, naming the
direction, the price path, the single key catalyst and the exact
invalidation level, as the competition requires.

## Competition

Built for the make.fun bounty **BTC Tomorrow: Sharpest Price Call Wins**
— a program that writes tomorrow's BTC call: direction, key catalyst,
exact invalidation level. Hedged and vague calls lose to the sharpest one.

[![BTC Tomorrow](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Kopler12/btc-tomorrow-call/rank.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Kopler12/btc-tomorrow-call/reward.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

## License

MIT — see [LICENSE](LICENSE).
