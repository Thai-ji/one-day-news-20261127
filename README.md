# The World in One Day — Friday 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Thai-ji/one-day-news-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Thai-ji/one-day-news-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

A single 1024×1024 poster for the `news-image-20261127` bounty on make.fun: everything that mattered in the world on Friday 27 November 2026, drawn onto one page instead of scattered across forty tabs.

## What is on the page

- **39 stories, 11 regions, 24 topics.** Every entry carries a confidence tier — OFFICIAL, CONFIRMED, REPORTED or CLAIM — so a published ministry statement and a single-sourced rumour are never drawn with the same weight.
- **Every story belongs to that Friday, and only that Friday.** A date audit walks the day line by line and names the earlier background events it deliberately left out, so no older event can pass itself off as Friday's news.
- **13 hand-drawn scenes, illustrations rather than photographs,** with the day's UTC timeline running underneath them so the reader can see what happened before, during and after the main beats.

## Running it

`main.py` targets Python 3.13 and uses nothing outside the standard library. Run it inside the repository and it resolves `entry.png` from its own location, checks the PNG signature and the 1 MiB ceiling, then copies the file to `/output/entry.png` (`MAKEFUN_OUTPUT_DIR` overrides the folder). Every run writes byte-identical output.

## Licence

MIT licence.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
