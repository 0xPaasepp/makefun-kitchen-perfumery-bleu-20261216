#!/usr/bin/env python3
"""Bleu de Chanel-inspired kitchen perfume, from the public notes only.

Sized for a home scale: 10.0 g of fragrance oils in 40.0 g of alcohol,
a 50.0 g bottle at 20% oils. The pyramid follows the brief: lemon and
mint on top, ginger and grapefruit in the heart, and a heavy woody
base of cedarwood, sandalwood and incense to anchor it.
"""

import os

# (note, grams) grouped by layer; potent mint, ginger and incense stay
# small so they lift the blend instead of taking it over.
TOP = [("lemon", 1.8), ("mint", 0.6)]
HEART = [("grapefruit", 1.7), ("ginger", 0.9)]
BASE = [("sandalwood", 2.2), ("cedarwood", 2.0), ("incense", 0.8)]
ALCOHOL_G = 40.0


def _layer(name, notes):
    parts = ", ".join(f"{note} {grams:.1f} g" for note, grams in notes)
    return f"{name}: {parts}."


def build_entry():
    oils = sum(grams for _, grams in TOP + HEART + BASE)
    total = oils + ALCOHOL_G
    lines = [
        f"Bleu de Chanel-inspired kitchen perfume ({total:.1f} g, 20% oils)",
        "You need a 0.1 g scale, a clean 50 ml spray bottle and",
        "fragrance oils for each note.",
        "Weigh the oils into the bottle, taring between each,",
        "base first, then heart, top notes last:",
        _layer("Base", BASE),
        _layer("Heart", HEART),
        _layer("Top", TOP),
        f"That is {oils:.1f} g of oils. Add {ALCOHOL_G:.1f} g perfumer's alcohol",
        "(95% ethanol), cap and shake 30 seconds until clear.",
        "Macerate 14 days in a dark, cool cupboard, shaking daily",
        "for the first week, then rest 2 days. Label the date and",
        "keep it from heat and sunlight; the woods soften as the",
        "citrus settles. Keep away from flames.",
        "Patch test: dab one drop inside your elbow, wait 24 hours,",
        "and do not wear it if skin itches, burns or reddens.",
    ]
    return "\n".join(lines)


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 800, len(entry)
    for note in ("lemon", "grapefruit", "mint", "ginger",
                 "cedarwood", "sandalwood", "incense"):
        assert note in entry, note
    oils = sum(grams for _, grams in TOP + HEART + BASE)
    assert abs(oils - 10.0) < 1e-9, oils
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
