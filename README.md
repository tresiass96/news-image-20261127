# Friday 27 November 2026 — The World in One Day

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/tresiass96/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/tresiass96/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Entry](https://img.shields.io/badge/entry-40%20stories%20%E2%80%A2%2010%20regions%20%E2%80%A2%2019%20fields-green)](entry.png)

One image summing up the world's news of **Friday 27 November 2026**,
for the make.fun bounty `news-image-20261127` ($100, top 50 paid).
Deadline 29 Nov 2026 07:00 WIB; results 13 Dec 2026.

![Friday 27 November 2026 — 40 stories](entry.png)

## What it is

- **40 stories, 10 regions, 19 fields** — 3 hero cards, 10 cards, 27 more
  in the list below, plus a UTC timeline, a numbers panel, a world map
  and a date check.
- Every story happened or was first reported on Friday 27 November 2026
  (any time zone). The date-check strip names what was deliberately left
  out: earlier-day items and things that had not happened yet.
- Every number was checked against at least two independent reports
  (Reuters, AP, AFP, BBC, Al Jazeera, and official releases: US Central
  Command, GOV.UK, FAO/WFP, INSEE, RNZ, ISU). Confidence is labelled on
  every card: OFFICIAL / CONFIRMED / REPORTED / CLAIM.
- Drawn scenes, not photos. No speculation shown as fact.

## Headlines

1. **US disables a blockade runner** — Pacific Archer, Gulf of Oman
2. **Chinese shares soar** — CSI 300 +4.2%, best day since Oct 2024
3. **New Zealand's coalition falls a seat short** — 65 of 130, 66 needed

## How it is built

`render.py` (Python + Pillow, run locally in this session only) draws
`entry.png` (1024×1024, ~211 KB). `main.ts` (Node 22, standard library
only) copies `entry.png` to `/output/entry.png` — the program the
grader runs, twice, with identical bytes both times.

```sh
python3 render.py                 # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # playtest
```

## Licence

MIT — see [LICENSE](LICENSE).
