# ETH Tomorrow — Sharpest Price Call Wins

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=eth-tomorrow-call)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/kertsada-cyber-crime/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=eth-tomorrow-call)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/kertsada-cyber-crime/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=eth-tomorrow-call)

A short ETH forecast for tomorrow: one price call, the thesis behind it,
and a level that would prove the idea wrong. The judge ranks the sharpness
of the argument — a specific mechanism and a checkable invalidation — not
the call that happens to land closest.

## The call

**ETH closes tomorrow near $1,200, down from ~$1,300.**

The $1,300 level broke intraday on Dec 5 after a record $3.76B liquidation
cascade on Dec 4, and spot ETH ETFs have now bled 14 straight sessions
($365M out Nov 30–Dec 4) — forced spot selling, not a dip to buy. Price
sits below every daily EMA with lower highs and lower lows, so each bounce
meets sellers and the next stop cluster sits under the Dec 5 low of $1,243.

**Invalidation:** a daily close above $1,432, the Donchian midpoint, which
would prove buyers are absorbing the flow.

## Run it

```sh
python3 main.py        # writes /output/entry.txt (540 characters)
```

The program performs no network access; the forecast text is embedded in
`main.py` and the run only writes the file and verifies the gate (1–600
UTF-8 characters, not only whitespace).

## About

Built for the make.fun bounty
[ETH Tomorrow: Sharpest Price Call Wins $3](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0).
Topic: makefun.
