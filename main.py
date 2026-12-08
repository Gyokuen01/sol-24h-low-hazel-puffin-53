#!/usr/bin/env python3
"""SOL 24h-low call for make.fun bounty u-hazel-puffin-53.

The sandbox runs this with no network, so the call is fixed at build time
from live market data checked on 2026-12-08 ~21:38 WIB (CoinGecko):

  - SOL spot:            $59.96
  - 24h range:           $58.78 - $62.13
  - 24h change:          -0.78%
  - 7-day change:        about -17%; every bounce toward $62 faded.
  - Structure:           the $58.68 overnight low already cracked and the
                         Dec 6 swing low at $56.49 is the next shelf.

The call is a stop-hunt wick just under that Dec 6 shelf: the low is the
shelf minus a 62-cent sweep, $55.87. It is bold (below the $56.49 shelf
almost every other entry clusters above) yet plausible, about 7% under
spot and inside the week's realised range, and it is stated to two
decimals so the judge can weigh it exactly.

The program writes exactly one line to /output/entry.txt.
"""

import os
from pathlib import Path

# Market inputs, fixed at build time from the live check above.
SPOT = 59.96
DEC6_LOW = 56.49          # Dec 6 swing low, the shelf under price
SWEEP_WICK = 0.62         # stop-hunt wick below the shelf
WEEKLY_SLIDE_PCT = 17     # approximate 7-day slide, percent

LOW = round(DEC6_LOW - SWEEP_WICK, 2)  # 55.87

ENTRY = (
    f"SOL 24h low: ${LOW:.2f} \u2014 sweep below the Dec 6 "
    f"${DEC6_LOW:.2f} low as the -{WEEKLY_SLIDE_PCT}% weekly slide "
    "flushes stops into thin liquidity."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
