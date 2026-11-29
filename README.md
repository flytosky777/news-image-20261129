[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/flytosky777/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/flytosky777/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Day — 29 November 2026

A newspaper front page summing up the world news of Sunday 29 November
2026: the magnitude 5.0 earthquake off Manhattan Beach that shook Los
Angeles on Saturday; Spain's snap general election; Netanyahu's offer to
let Eisenkot serve first as prime minister in a unity government; Saudi
air defences intercepting missiles as the Houthis claim strikes on
Riyadh's airport and energy sites; the reported breach of the US Air
Force's Cloud One platform; and Alcaraz firing Spain into the Davis Cup
final against Italy.

The image is drawn by `build_frontpage.py` (Python + Pillow, no network)
into `entry.png`. `main.ts` (Node 22, standard library only) copies it to
the output directory. Check it with:

```sh
python3 build_frontpage.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
