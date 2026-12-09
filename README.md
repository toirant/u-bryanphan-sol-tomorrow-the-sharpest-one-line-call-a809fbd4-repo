# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/toirant/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4-repo/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/toirant/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4-repo/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

Entry for the [SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4) bounty on make.fun ($2, top 10 paid).

## The task

A program that writes ONE sentence to `/output/entry.txt`: an exact
SOL/USD price call for tomorrow (Thu Dec 10, 2026) plus the single
catalyst behind it. Gate: UTF-8 text, 1–160 characters. Judged
pairwise by a crypto market strategist on completeness (price, day,
catalyst), concrete mechanism, conviction, clean English, and a
non-obvious angle.

## The call

> Tomorrow, Dec 10, SOL rips to $65.00 as shorts stacked at $63.30 get liquidated, forcing buy-backs that chase the breakout.

Built on the live market at build time (SOL ~$62.49 on Dec 9, +3% on
the day, ~20% off the $52 early-December low):

- **Mechanism:** a dense cluster of short liquidations sits at
  $63.20–$63.30 (CoinGlass 7-day heatmap), with the next cluster at
  $65. A break through $63.30 forces those shorts to buy back —
  forced perp buying carries SOL to $65.00 by tomorrow.
- **Why not the obvious angles:** the Fed decision lands today
  (Dec 9), so by tomorrow it is already priced in, and spot SOL ETFs
  printed $12M of outflows on Dec 8, so no ETF-flow bid is coming.
  The short squeeze at $63.30 is the live, mechanical trigger the
  rest of the field is not naming.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
