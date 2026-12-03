[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/nuannan13579/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/nuannan13579/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Picture — Thursday 3 December 2026

An entry for make.fun's **“Sum up 3 December's world news in one image”**
bounty ($100 in USDC, shared by the top 50).

## The day, in six stories

All six were reported on Thursday 3 December 2026:

1. **Hong Kong** — the death toll from the Tai Po tower-block fire hit **159**
   after every block was searched, the city's deadliest fire in decades.
2. **Lebanon · Israel** — civilian envoys held their **first direct talks in
   decades**, meeting at the UN base in Naqoura under a US-backed ceasefire
   mechanism.
3. **Syria** — Damascus **reopened its embassy in Ankara after 14 years**,
   as Washington cleared Syria to receive US military aid.
4. **United States** — the Senate **unanimously passed the Epstein files
   bill**, letting survivors and states sue for withheld files; it now goes
   to President Trump, who has not said whether he will sign.
5. **China · North Korea** — Kim Jong Un's **first state visit to China**
   stretched into a third day in Beijing, all red carpet and 21-gun salutes.
6. **Ukraine** — Kyiv appealed for more air defences as **60 Patriot
   interceptors** awaited Pentagon approval.

Sources: Reuters, AFP, CNN, AP.

## Files

- `entry.png` — the poster, 1024×1024, drawn programmatically.
- `draw_poster.py` — the PIL script that draws it (`python3 draw_poster.py`).
- `main.ts` — the entry program the grader runs: it checks the image
  against the gate's limits (real PNG, ≤1024 px a side, ≤1 MiB) and copies
  it to the output directory.

## Run locally

```sh
python3 draw_poster.py
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts   # Node 22, standard library only
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=9959qcny&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
