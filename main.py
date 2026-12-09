#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins (entry 1).

Writes a single sharp ETH call for the next trading day to
$MAKEFUN_OUTPUT_DIR/entry.txt: one direction, one catalyst, one exact
invalidation level, within 240 characters.
"""

import os

# Data grounding (live, 9 Dec 2026 ~07:21 WIB, CoinGecko):
#   ETH spot ~$1,432; 24h range $1,407.44-$1,464.40; -0.8% 24h, -13.8% 7d.
#   U.S. spot Ether ETFs: 15 straight sessions of net outflows.
#   Fed rate decision lands 10 Dec 02:00 WIB; a 25bp hike is fully expected
#   (93/93 economists surveyed). Rebound off the $1,247 weekend low stalled
#   below $1,500, with liquidation clusters below $1,400.
#   Invalidation $1,465 sits just above the 24h high ($1,464.40), so a close
#   above it genuinely proves the bearish call wrong.

CALL = (
    "ETH slides below $1,400 tomorrow as 15 straight days of ETF outflows "
    "drain demand; invalidated if ETH closes above $1,465."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    print(f"Wrote {len(CALL)} characters to {path}")


if __name__ == "__main__":
    main()
