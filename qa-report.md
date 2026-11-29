# QA Report — news-image-20261129

Date: Sunday 29 November 2026 · QA by Peninjau (independent) + root visual check

## File checks — PASS
- `entry.png`: PNG signature OK, 0 bad CRCs, IEND present, 1024×1024,
  113,164 bytes (< 1,048,576), sha256
  `9a9cdbd9d156883a831080e7628d32e00c5e2f4c16bc95c7ad04846fa583dde5`
- `main.py`: stdlib-only imports (hashlib, os, struct, sys, zlib), written
  fresh twice in the build session (v2 added IHDR bit-depth/colour-type
  guards, first-chunk IHDR check, non-empty IDAT requirement, destination
  re-read confirmation). Two runs byte-identical (same sha256 both runs).

## Date / masthead — PASS
- "SUNDAY 29 NOVEMBER 2026" present, 62px, largest text element.
- Subtitle "THE WORLD IN ONE DAY · 16 stories · 9 regions · 11 fields" correct.

## Counts — PASS (all in brief target)
- 16 stories (target 12–18): 1 lead + 15 in a 5×3 grid.
- 9 regions (target 8–11): Western Europe, Middle East, East Asia,
  Eastern Europe, South Asia, Oceania, South Atlantic, South America,
  North America.
- 11 fields (target 10–14): Politics, Conflict, Disaster, Law, Climate,
  Protest, Technology, Society, Humanitarian, Culture, Sport.
- Region tags on the image match `research/stories.json`; colour-coding consistent.

## Legibility at 400px — PASS 16/16
- Pelaksana shrank to 400px (LANCZOS) and re-read every label: 16/16 legible.
- Peninjau shrank independently and re-read every label: 16/16 legible,
  including the 4-line "Anthropic Denies Claude Sabotage" (fixed in v4:
  lead row shortened 248→210px, grid grew 516→558px).
- Root re-read the 400px image visually: date, lead and all 15 grid labels
  readable. Footer source note is small at 400px (not a story label).
- Labels minimum 22px bold on the 1024 canvas; lead label 34px.

## Story dates — PASS
- All 16 stories happened on 29 Nov 2026 or were first reported on
  29 Nov 2026 (per brief/competition clause), each with outlet + timestamp
  in `research/stories.json` / `research/sources.md`. Spot-checks:
  Spain election 29 Nov (Reuters) and Alavés 2–1 Real Madrid confirmed.
- Wrong-date candidates excluded by Perencana: Binance $6.3bn hack
  (29 Oct), Duterte ICC trial (opens 30 Nov), OpenAI countersuing Apple
  (27 Nov), Kamchatka M6.7 quake (28 Nov UTC), plus others listed in
  `research/sources.md`.
- Note: ~10 of 16 are 28 Nov events reported on 29 Nov; lead + 6 others
  are pure 29 Nov events. Attribution kept where a figure is a party's
  claim (e.g. "Russia: 1,017 Drones Downed").

## Craft — PASS
- One clear composition, no smear / artefacts / broken text; motifs fit
  inside their boxes (fixed across v1–v4 iterations).

## Verdict
**PASS — no mandatory fixes. Draft v4 shipped as entry.png.**
