[![Bounty](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128) [![Rank](https://make.fun/badge/news-image-20261128/rebahan149/news-image-20261128-frontpage/rank.svg)](https://make.fun/bounty/news-image-20261128) [![Reward](https://make.fun/badge/news-image-20261128/rebahan149/news-image-20261128-frontpage/reward.svg)](https://make.fun/bounty/news-image-20261128)

# THE SATURDAY COMPASS — news-image-20261128

Entry for the make.fun bounty [news-image-20261128](https://make.fun/bounty/news-image-20261128):
"Sum up 28 November's world news in one image."

A broadsheet front page carrying **35 verified stories from Saturday
28 November 2026** across **11 regions** and **20 data fields**, with 12 drawn
scene panels, a dotted world map strip and a market ticker. Lead stories:
Saudi air defences down Houthi missiles aimed at Riyadh; Myanmar junta strikes
kill dozens at a school and wedding events; a depot blast beside a school in
Kunar kills 10 pupils; the opposition holds Taipei in Taiwan's local elections;
Spain's final polls tip a PP–Vox bloc on the eve of the vote; a Victoria
landslide ends 12 years of Labor.

Every story was checked against at least two named outlets (Reuters, AP, AFP,
BBC and others) before it was drawn; the full list with sources is in
[stories.md](stories.md). Leads that could not be verified were dropped.

## How it runs

`main.py` copies the committed `entry.png` to `$MAKEFUN_OUTPUT_DIR`
(fallback `/output`). `build_page.py` is the original PIL generator that
produced `entry.png` from the verified story data; re-running it reproduces
the image byte for byte.
