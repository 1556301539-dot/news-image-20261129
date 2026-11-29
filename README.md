# The World in One Page — 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/1556301539-dot/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/1556301539-dot/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

**One day, one image.** This entry sums up the world news of Sunday,
29 November 2026, in a single broadsheet front page — *Broadsheet Dusk*:
deep navy, amber and signal red on warm paper.

## What the image shows

- **3 lead scenes** — Spain votes in a snap election; OPEC+ meets to set
  its 2027 framework; the Saudi-led coalition hits back after a Jazan attack.
- **8 small scenes** — Netanyahu–Eisenkot unity talks, the Davis Cup final,
  the Qatar Grand Prix, Gukesh–Sindarov Game 5, Russia's drone claim, the US
  intercept of an alleged Iran blockade-runner, El Niño floods in Peru and
  Ecuador, and Erdogan's approval of the Mecca defence pact.
- **A world map** with 8 numbered places, **a six-number strip**, **a UTC
  timeline** of the day's key moments, and **30 one-line briefs** — every one
  verified as 29 November 2026 (see `SOURCES.md` for the source of each
  story, the verification tier, and the DATE CHECK box of excluded items).
- Each story carries a label: **OFFICIAL** (confirmed by an authority),
  **REPORTED** (reported in the day's editions), or **CLAIM** (one side's
  claim, shown as a claim).

## How it runs

`main.py` is a standard-library-only Python program. It copies the image
bundled beside it to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`),
verifying the file's SHA-256 before and after the copy. It reads nothing else,
uses no network, and writes the same bytes on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Verification

- Image: 1024 × 1024 PNG, 166,614 bytes (limit 1 MiB).
- SHA-256:
  `cd79a0126185978e5df2c917cffc71d0c6942a0726dbe06fe1589a76c93ff52c`
- The renderer (`work/render.py` in the build session) was run twice with
  byte-identical output, and `main.py` was run twice from a clean state with
  byte-identical output and exit code 0.

## Files

- `main.py` — the entry program (38 lines, standard library only).
- `entry.png` — the image.
- `SOURCES.md` — all 30 stories with sources and the DATE CHECK exclusions.
- `LICENSE` — MIT.

## License

MIT — see `LICENSE`.
