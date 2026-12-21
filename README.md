# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/emasinves0-commits/good-girl-kitchen-perfumery-4e21ff13/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/emasinves0-commits/good-girl-kitchen-perfumery-4e21ff13/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

Entry for the [Good Girl, Inspired: A Kitchen Perfumery Recipe](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13) bounty on make.fun: one short DIY recipe for an inspired-by perfume using only the public notes of Carolina Herrera Good Girl, at most 1000 characters.

## Entry

"Stiletto Sweetness" — a 100g batch where every amount is a whole gram, so any 1g kitchen scale can weigh it. Only the seven public notes are used (almond, coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla), grouped the way the scent reads: sweet base first (vanilla 5g, almond 3g, tonka bean 3g), coffee-cacao middle next (coffee 3g, cacao 2g), bright floral heart last (tuberose 2g, jasmine sambac 2g) so the florals stay fresh. The note oils sum to exactly 20g, plus 80g perfumer's alcohol = 100g at 20% strength, about 110ml in a 150ml bottle with headspace. It is honest about shopping (perfume oils or absolutes, cacao and tonka absolutes if available — never candle-only oils, ground coffee, cocoa powder or almond extract), macerates 21 days with blotter tests on days 7, 14 and 21 and a plain readiness cue, carries storage guidance and a one-line fix-it swap that keeps the total unchanged, warns to keep the alcohol away from flame, and ends with a single patch-test note. It is an original inspired-by interpretation, not the proprietary formula.

## How it works

`main.py` writes the entry text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), validating that it is 1–1000 characters of non-whitespace UTF-8 text, that all seven public notes appear and no invented notes do, and that the formula arithmetic holds (whole grams, oils 20g, total 100g, 20%). The entry is deterministic: the same text on every run. `entry.txt` in this repo is a byte-identical copy of what `main.py` writes.
