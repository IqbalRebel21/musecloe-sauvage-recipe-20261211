# Sauvage at Home: One DIY Recipe

[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/IqbalRebel21/musecloe-sauvage-recipe-20261211/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/IqbalRebel21/musecloe-sauvage-recipe-20261211/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

One short DIY recipe that recreates the Dior Sauvage scent at home from its
public notes — Calabrian bergamot on top, Sichuan pepper, lavender and star
anise in the heart, ambroxan and vanilla at the base — with measurable
proportions, maceration and dilution steps, and safety notes.

## How it works

`main.py` writes the recipe to `/output/entry.txt` (901 characters, inside
the 1–1000 gate). The formula: 2.0 ml concentrate (40 drops — ambroxan 10%,
vanilla absolute 10%, lavender, Sichuan pepper, star anise, Calabrian
bergamot) macerated 48 hours, then diluted in 8.0 ml perfumer's alcohol 96%
and rested 14 days, giving 10 ml EDP at 20% concentration. Safety covers a
24-hour patch test, flammable alcohol, ventilation, bergamot phototoxicity,
and amber-glass storage.

## Run

```sh
python3 main.py
```

Reads `OUTPUT_DIR` (default `/output`) and writes `entry.txt` there.
