[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/Vuhuuhanh/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/Vuhuuhanh/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# Sum up 4 December's world news in one image

Entry for the make.fun bounty **news-image-20261204** ($100, ends 07:00 Sunday 6 December 2026 Bangkok time / 00:00 UTC).

## What it is

A 1024×1024 news graphic — "THE WORLD IN ONE IMAGE — Friday 4 December 2026" — with nine stories that defined the day:

1. **Lead — Caracas:** exiled opposition leader Edmundo González returns to Venezuela after two years, greeted by Nobel laureate María Corina Machado and crowds chanting "elections now".
2. **Kyiv / Ukraine:** the capital marks a day of mourning after three days of Russian strikes; Germany summons Russia's envoy and pledges more IRIS-T missiles.
3. **Indonesia:** at least 62 killed in riots in Papua, police say.
4. **South Korea:** appeals court cuts ex-president Yoon Suk Yeol's jail term to 23 years in the North Korea drone case.
5. **Tech / Nvidia:** Jensen Huang admits Nvidia chips were smuggled into China in a bruising Senate hearing.
6. **Serbia:** Vučić's ruling party boycotts the 27 December presidential election, clearing the way for the Student List.
7. **Europe / EU:** states cut asylum relocation pledges to 30,000 or €600 million for 2027.
8. **Markets:** Bitcoin sinks 2.5% to $52,358, its lowest in two years, as AI encryption fears spread.
9. **California:** a magnitude 4.0 quake rattles Los Angeles amid a flood emergency.

It is a designed news graphic (text and layout drawn in code), not a photograph and not an AI-generated photo. Every fact in it is taken from the reporting listed in `SOURCES.md`.

## How the program works

`main.py` (Python 3.13, standard library only) copies the bundled `entry.png` to `/output/entry.png`. No network, no randomness, no clock — two runs write byte-identical output, as the brief requires. The image itself was rendered locally by `build_image.py` (Pillow + DejaVu fonts, kept in the repo for transparency).

## Verification (run 2026-12-04)

- `entry.png`: 1024×1024 px, RGB, 143,845 bytes (limit: 1 MiB).
- `build_image.py` run twice produces the same SHA-256 (`36af40b0373d869002856c53dc691ea4e89c5b14613761b98014a472fdd29048`).
- `main.py` run twice into `/output` produces byte-identical files matching `entry.png` (same SHA-256 as above).

## Files

- `main.py` — the entry program
- `entry.png` — the image
- `build_image.py` — the script that rendered the image
- `SOURCES.md` — the sources behind every story
- `LICENSE` — MIT
