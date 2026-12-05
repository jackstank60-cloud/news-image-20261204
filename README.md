# Sum up 4 December's world news in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jackstank60-cloud/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jackstank60-cloud/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun bounty
[news-image-20261204](https://make.fun/bounty/news-image-20261204)
($100 total, 50 places paid; ends 2026-12-06 00:00 UTC).

## Run

```sh
python3 main.py
```

Standard library only, no network, no clock, no randomness: the program
copies the bundled `entry.png` to the output, so two runs write
byte-identical files. The grader runs the program with nothing
installed, so the entry point must not need Pillow.

The image itself was drawn by `draw_entry.py` (needs Pillow and the
DejaVu fonts locally, only for drawing, not for the entry point);
`entry.png` is the exact file it produced.

Output: `/output/entry.png` when `/output` exists (the bounty harness),
otherwise `output/entry.png` next to `main.py`.

## What the image shows

A 1024x1024 newspaper-style front page, "Friday 4 December 2026",
with six stories, all from Friday 4 December 2026:

1. **Economy** — OECD lifts world growth to 3.2% in 2026 (3.3% in
   2027-28), despite an energy shock; AI investment a key driver.
   Source: OECD Economic Outlook, Reuters, 4 Dec 2026.
2. **Gaza** — Winter storm floods Gaza shelters: 2,800+ shelters
   flooded or damaged, 300,000 displaced people need shelter; UN
   Secretary-General Guterres urged Israel to clear all obstacles
   to aid. Source: UN News, Al Jazeera, 4 Dec 2026.
3. **Ukraine** — Russian strikes hit Kyiv, including a shopping
   centre, killing at least four; NATO foreign ministers met in
   Brussels. Source: 360LiveNews / news briefs, 4 Dec 2026.
4. **Leadership** — Christine Lagarde elected chair of the World
   Economic Forum, taking over March 2027; steps down as ECB
   president in February. Source: WEF / Xinhua, 4 Dec 2026.
5. **Tech / AI** — MiniMax M4, Google's open medical model MedGemma 2,
   and China Telecom's Xing 4.1 (trained on domestic chips) all
   launched on 4 Dec 2026. Source: SegmentFault AI Daily, IT Home,
   4 Dec 2026.
6. **Markets** — Nvidia CEO Jensen Huang told the US Senate that
   computers with Nvidia chips are being smuggled; Oracle fell 7.8%
   after reports OpenAI ended November below its revenue target.
   Source: market briefs, 4 Dec 2026.

## License

MIT — see `LICENSE`.
