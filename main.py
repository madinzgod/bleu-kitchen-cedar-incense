#!/usr/bin/env python3
"""Bleu Kitchen: an original inspired-by recipe in grams.

Writes the competition entry (entry.txt, 1-800 characters) to
/output/entry.txt, falling back to ./output for local runs.
"""
import os

ENTRY = """Bleu Kitchen 30 g, 20% oils: citrus over cedar-incense
Oils 6.0 g: grapefruit 1.1, lemon 0.9, mint 0.3, ginger 0.5, cedarwood 1.3, sandalwood 1.2, incense 0.7; perfumer's alcohol 24.0 g.
Balance: citrus 1/3 of oils, bright; mint/ginger low, cooling, not medicinal; sandalwood softens incense, woods+incense over half: dry base lasts.
Mix: tare amber bottle (0.1 g scale). Base first, swirl, ginger/mint next, citrus last; rest oils 24 h. Alcohol in three parts, swirling each time; cap, shake 30 s, label date.
Macerate 14 days dark/cool (never warm/wet), shake daily week one. Chill 24 h, coffee-filter if cloudy, decant, rest 48 h. Strip-test days 7/14: citrus, then smoky-woody dry-down. Wear 2 sprays.
Safety: patch-test inside elbow 24 h; skip if itches, burns or reddens; keep off broken skin/eyes."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(f"entry: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
