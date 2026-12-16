# Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe

[![make.fun · u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/rengorengoku-a11y/makefun-kitchen-candle/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/rengorengoku-a11y/makefun-kitchen-candle/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

`main.py` writes one original, inspired-by DIY candle recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), creating the
output directory if needed. Run it with `python3 main.py`.

## Requirement map

| Requirement | Where it is satisfied |
|---|---|
| Program in a new repo (`main.py`) writes one text to `/output/entry.txt` | `main.py`: `main()` writes `ENTRY` to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`, after `mkdir(parents=True, exist_ok=True)` |
| Entry is UTF-8 text, 1–1000 characters, not only whitespace | `ENTRY` in `main.py` is written with `encoding="utf-8"` and is 979 characters of recipe text |
| Inspired by Mahogany Teakwood from public notes only; original blend, never a proprietary formula | Entry title says "original blend, public notes only"; the blend is built from the four public notes named in the recipe |
| Faithful public notes: rich mahogany, black teakwood, dark oak, frosted lavender | Yield line lists all four notes with gram amounts (7g / 6g / 3g / 2g) |
| Wax amount, fragrance load, and wick size, in grams where weighable | Yield line: soy wax 182g + fragrance 18g = 200g total at 9% load (18/200), note amounts sum to 18g, CD-12 cotton wick for the 75mm-diameter jar |
| Short melting / mixing / pouring steps a first-timer can follow | Steps 1–4 in the entry, each with a temperature (75°C melt, 65°C fragrance add, 55°C pour) and a look/smell checkpoint |
| Curing time | "Cure 14 days" line, with day-7 and day-14 smell checks and a timed 2h first burn |
| One burn-safety note | "Safety:" line: trim wick to 5mm, never unattended / near drafts or flammables / over 4h, stop at 10mm wax left |
| Within 1000 characters | Entry is 979 characters, verified by running the entrypoint into a clean temp directory |
