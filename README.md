# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/ZKCLJW/btc-tomorrow-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/ZKCLJW/btc-tomorrow-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

## The call

Bitcoin drifts down toward **$45,500** tomorrow as traders fade the relief rally into the Fed meeting opening December 8, with a 25bp hike for December 9 already fully priced and the 2027 dot plot looming. The call is dead if BTC closes the day above **$49,400**.

In short: short the relief rally into the Fed, target $45,500, invalidation on a daily close above $49,400. Live price at build time was about $47,100 (CoinGecko, Dec 7 ~16:36 PST), between the two levels, so both remain live.

## Run

```sh
python3 main.py
```

The program writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback: `/output/entry.txt`). Python standard library only, no network access.

## Gate note

`main.py` self-validates before writing: the entry must be 1–400 UTF-8 characters, 1–2 sentences, and must name tomorrow's price move, the single key catalyst (the Fed meeting), and the exact invalidation level (daily close above $49,400). If any check fails, nothing is written and the program exits non-zero.

## License

MIT — see `LICENSE`.
