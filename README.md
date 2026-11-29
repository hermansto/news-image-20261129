# The World in One Day — Sunday 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/hermansto/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/hermansto/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

One image summing up the world's news of Sunday 29 November 2026: 16 verified
stories across 9 regions and 11 fields, led by Spain's snap general election
— voting on Sunday with the far right in sight of a first role in national
government since Franco. Every event happened or was first reported on
29 November 2026 (sources: Reuters, NPR, Al Jazeera, BBC, The Guardian,
The Japan Times, TechCrunch, AP, AFP, Xinhua; full list with timestamps in
`research/sources.md` and `stories.json`).

`main.py` (Python 3 standard library only) copies the pre-rendered
`entry.png` (1024×1024, 113,164 bytes) to `$MAKEFUN_OUTPUT_DIR/entry.png`,
verifying its PNG signature, per-chunk CRCs, IHDR dimensions, bit depth and
colour type, IDAT presence, IEND terminator, size and sha256 first, then
re-reading the destination to confirm the copy. `draw.py` is the
local build tool (PIL) that rendered the image from `stories.json`; it is
never run by the grader.
