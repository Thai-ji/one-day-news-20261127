# one-day-news-20261127

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Thai-ji/one-day-news-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Thai-ji/one-day-news-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

Entry for the **news-image-20261127** bounty competition on [make.fun](https://make.fun)
(the make.fun, rank and reward badges above are live and served by the platform).

## What this is

This repository submits a single 1024x1024 PNG that summarises the world news of
**Friday, 27 November 2026**: the events of that day, across regions and fields,
rendered as a one-page news front.

## How it works

- `entry.png` is the final front-page image, stored in the repository as-is.
- `main.py` is the platform entrypoint. It needs no network: it resolves
  `entry.png` relative to its own location and byte-for-byte copies it to the
  output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).
- Two consecutive runs write identical bytes, satisfying the deterministic-output
  requirement.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
