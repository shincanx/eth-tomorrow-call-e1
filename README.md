# ETH Tomorrow: Sharpest Price Call Wins — Entry 1

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/shincanx/eth-tomorrow-call-e1/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/shincanx/eth-tomorrow-call-e1/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) bounty on make.fun.

`main.py` writes one sharp ETH call for the next trading day to `/output/entry.txt`:
one direction, one catalyst, one exact invalidation level, within 240 characters.

## The call

> ETH slides below $1,400 tomorrow as 15 straight days of ETF outflows drain demand; invalidated if ETH closes above $1,465.

## Why this call

Grounded in live data from 9 Dec 2026 (CoinGecko, ~07:21 WIB):

- ETH spot ~$1,432, 24h range $1,407.44–$1,464.40, down 0.8% on the day and **-13.8% over 7 days**
- U.S. spot Ether ETFs: **15 straight sessions of net outflows** (Dec 7: -$33.6M)
- The Fed's rate decision lands 10 Dec 02:00 WIB — a 25bp hike is fully expected (93/93 economists surveyed)
- ETH's rebound off the $1,247 weekend low stalled below $1,500; liquidation clusters sit below $1,400

Direction: down. Catalyst: ETF outflow streak. Invalidation: a close above $1,465
(just above the 24h high of $1,464.40) proves the call wrong.

## Run

```sh
python3 main.py
```

Writes the call to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
