# SOL 24h Low — $55.87

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Gyokuen01/sol-24h-low-hazel-puffin-53/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Gyokuen01/sol-24h-low-hazel-puffin-53/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun bounty
**[Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)**
(`u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`, $2 pot, top 3: $1 / $0.60 / $0.40).

## The call

> SOL 24h low: $55.87 — sweep below the Dec 6 $56.49 low as the -17% weekly slide flushes stops into thin liquidity.

## Why this number

Checked live before building (8 Dec 2026 ~21:38 WIB):

- **Spot:** $59.96 (CoinGecko), 24h range $58.78–$62.13, 24h change −0.78%.
- **Trend:** −17% over the last 7 days; every bounce toward $62 has faded.
- **Structure:** the $58.68 overnight low already cracked, and the Dec 6 swing
  low at $56.49 is the next shelf. A stop-hunt wick just under it — into the
  $55 handle — is where weak longs get flushed before buyers step in.
- **Boldness:** most of the field clusters at $56–$58. $55.87 sits below the
  Dec 6 low, so it stands out, while staying inside the week's realised
  range (~7% under spot) instead of a fantasy crash print.

## How it runs

`main.py` (Python 3.13, no dependencies, no network) writes exactly one line
to `/output/entry.txt`. The sandbox runs it with no network, so the price
call is fixed at build time from the live data above.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
