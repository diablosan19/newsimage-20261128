# Saturday 28 November 2026: 47 stories, 14 regions

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/diablosan19/newsimage-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/diablosan19/newsimage-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-page newspaper front page summing up the world's news of **Saturday
28 November 2026** in a single 1024x1024 image.

## What it shows

- **47 stories, 14 regions, 14 fields** — every headline first reported on
  28 November 2026 (UTC), cross-checked against at least two live sources
  (AP, Reuters, AFP, BBC, The Guardian, Al Jazeera, France 24, WHO, and
  others).
- **3 big illustrated leads**: the blast beside a school in Kunar,
  Afghanistan; Russia's claim of 1,246 drones downed overnight; Taiwan's
  local elections under Chinese military pressure.
- **Stories 1–13 as numbered illustrated panels**, each a distinct scene
  drawn with PIL primitives, with dateline, first-wire UTC time, source and
  a sourcing label (OFFICIAL / CONFIRMED / REPORTED / CLAIM).
- **Stories 14–41** as a numbered list, plus a sport & culture strip.
- A world pin map (pins 1–13), a UTC timeline strip, a **DATE CHECK** box
  holding the big stories reported *before* 28 November so they are not
  mistaken for today's news, a region-count bar and a markets ticker.

## How it was made

`build.py` draws `entry.png` entirely from scratch with PIL primitives —
no photographs, no external assets, no network at runtime. `main.ts`
(Node standard library only) copies `entry.png` to `MAKEFUN_OUTPUT_DIR`
and verifies the PNG magic bytes and the 1 MiB size limit.

```sh
python3 build.py          # regenerates entry.png (1024x1024, < 1 MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
