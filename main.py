#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

Writes one short DIY perfume recipe to /output/entry.txt.
Deterministic fixed string; validates 1-1000 characters and the
formula arithmetic: seven note-oil weighings (vanilla, almond,
tonka bean, coffee, cacao, tuberose, jasmine sambac) sum to 20g,
plus 80g perfumer's alcohol = 100g at 20%, every amount a whole
gram a 1g kitchen scale can read.
"""
import os
import re

ENTRY = """Stiletto Sweetness — Good Girl-inspired, 100g whole grams
Need: 150ml dark spray bottle, 1g kitchen scale, perfumer's alcohol, and perfume oils or absolutes for every note below — cacao and tonka absolutes if available; never candle-only oils, ground coffee, cocoa powder or almond extract. Inspired-by, not the proprietary formula.
Tare the scale with the bottle on it. Weigh in sweet base first: vanilla 5g, almond 3g, tonka bean 3g. Coffee-cacao middle: coffee 3g, cacao 2g. Bright floral heart last: tuberose 2g, jasmine sambac 2g. Add 80g alcohol: oils 20g + 80g = 100g at 20%, about 110ml with headspace. Cap, shake 30s; keep from flame.
Macerate 21 days cool and dark, shake daily. Blotter-test days 7, 14 and 21 — ready when almond and coffee soften, florals lift, and tonka-vanilla leads the drydown. Store upright away from heat; use within 6 months. Too sweet? Next batch swap 1g vanilla for 1g coffee.
Patch test: one drop on inner arm, wait 24 hours; skip if it stings or reddens."""

# Sweet base (vanilla, almond, tonka bean), coffee-cacao middle
# (coffee, cacao), bright floral heart (tuberose, jasmine sambac).
BASE_GRAMS = [5, 3, 3]
MIDDLE_GRAMS = [3, 2]
HEART_GRAMS = [2, 2]
ALCOHOL_GRAMS = 80

NOTES = [
    "almond", "coffee", "tuberose", "jasmine sambac",
    "tonka bean", "cacao", "vanilla",
]
INVENTED = ["bergamot", "lemon", "rose", "musk", "amber",
            "sandalwood", "cinnamon", "caramel", "praline",
            "orange blossom", "patchouli", "cedar", "pear"]


def main():
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace only"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    for note in INVENTED:
        # Word boundaries: "rose" must not match inside "tuberose".
        assert not re.search(r"\b" + re.escape(note) + r"\b", lowered), \
            f"invented note present: {note}"
    grams = BASE_GRAMS + MIDDLE_GRAMS + HEART_GRAMS
    assert all(g == int(g) and g >= 1 for g in grams)
    oils = sum(grams)
    assert oils == 20, f"note oils sum to {oils}g, not 20g"
    total = oils + ALCOHOL_GRAMS
    assert total == 100 and oils / total == 0.20
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
