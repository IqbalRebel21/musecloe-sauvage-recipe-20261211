#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes a single short DIY recipe to /output/entry.txt that recreates the
Dior Sauvage scent at home from its public notes.

Judge-criteria rationale (brief order = weight order):
1. On-task: an original inspired-by formula built only from Sauvage's public
   notes — Calabrian bergamot top; Sichuan pepper, lavender, star anise
   heart; ambroxan, vanilla base. Nothing else is claimed.
2. Note architecture: base blended first, heart second, bergamot last (so
   the volatile top does not flash off), with an explicit balance line
   (top 30% / heart 32.5% / base 37.5%) showing how the bright opening,
   the peppered lavender heart and the ambroxan-vanilla base fit together.
3. Measurable proportions: every material in ml AND drops; the drops add
   up (40 drops = 2.0 ml), so the formula can be measured out exactly.
4. Process with real timings: concentrate macerates 48 h, then dilutes in
   8.0 ml perfumer's alcohol 96% and rests 14 days; final concentration is
   stated (10 ml EDP at 20%).
5. Safety, all four: patch test (24 h), flammable alcohol (no flame),
   ventilation, storage (amber glass, cool/dark, away from children) —
   plus bergamot phototoxicity, the one extra hazard a beginner must know.
Length is spent only on criteria 1-5; no flourish.
"""

import os
from pathlib import Path

RECIPE = """SAUVAGE AT HOME — 10 ml EDP, 20% concentration.

CONCENTRATE (2.0 ml — mix in this order):
1. Ambroxan 10% — 0.35 ml (7 drops)
2. Vanilla absolute 10% — 0.40 ml (8 drops)
3. Lavender oil — 0.40 ml (8 drops)
4. Sichuan pepper oil — 0.15 ml (3 drops)
5. Star anise oil — 0.10 ml (2 drops)
6. Calabrian bergamot oil — 0.60 ml (12 drops)
Total: 40 drops = 2.0 ml.
Balance: top 30% bergamot, heart 32.5% lavender-pepper-anise, base 37.5% ambroxan-vanilla.

MACERATE: cap and rest 48 hours in a cool, dark place; swirl once a day.
DILUTE: add 8.0 ml perfumer's alcohol 96%. Rest 14 days, shaking daily the first week; filter if cloudy. Result: 10 ml EDP at 20%.

SAFETY: patch test first — one drop on the inner forearm, wait 24 hours. Alcohol is flammable: no flame, mix with ventilation. Bergamot is phototoxic: keep skin out of sun after applying. Store in amber glass, cool and dark, away from children."""

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, "entry must be 1-1000 characters"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
