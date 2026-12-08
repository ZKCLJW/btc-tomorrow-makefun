# BTC Tomorrow: Sharpest Price Call Wins

An entry for the make.fun competition **BTC Tomorrow: Sharpest Price Call Wins** (`u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94`): a small program that writes tomorrow's BTC call to `/output/entry.txt`.

## The call

> Tomorrow BTC gives back its relief rally and slides toward $45,500 from about $47,400 as traders sell ahead of the Fed meeting opening December 8, with a 25bp hike for December 9 already fully priced and the 2027 dot plot looming. The call is dead if BTC closes the day above $49,400.

Thesis: after a ~23–27% weekly crash, BTC's rebound stalls under the $49,387 weekly pivot — at the Dec 7 open it trades near $47,400 (24h range $45,846–$48,737), still below the pivot and above the $45,500 target, so both levels hold; the Fed meeting opening December 8 gives sellers the excuse to fade the relief rally into a fully-priced December 9 hike. One direction, one target ($45,500), one catalyst (FOMC), one checkable invalidation (daily close above $49,400).

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox expects. Python standard library only; no network; deterministic.

## Gate

The program self-validates before writing: the call must be 1–400 UTF-8 characters, 1–2 sentences, and must name both the $45,500 target and the $49,400 invalidation level. The submitted call is 284 characters in 2 sentences.

## License

MIT

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/ZKCLJW/btc-tomorrow-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/ZKCLJW/btc-tomorrow-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
