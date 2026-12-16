#!/usr/bin/env python3
"""Kitchen Bleu: a simple inspired-by perfume recipe in grams."""
import os

ENTRY = """Kitchen Bleu, 30 g (20% oils). Weigh on a 0.1 g scale into an amber bottle:
Top: lemon 1.0 g, mint 0.3 g.
Heart: grapefruit 1.2 g, ginger 0.5 g.
Base: cedarwood 1.4 g, sandalwood 1.0 g, incense 0.6 g.
Oils 6.0 g + perfumer's alcohol 24.0 g = 30.0 g.
Mix: base first, swirl; heart next, swirl; top last. Add alcohol in three parts, swirling each time. Cap, shake 30 seconds, label the date.
Bright, dry citrus-mint opens, grapefruit-ginger warms it, and half the oils are woody base, so it lasts without turning sweet.
Macerate 14 days dark and cool, shaking daily week one. If cloudy, chill overnight, coffee-filter it, rest 2 days. Wear 2 sprays.
Patch test: dab a drop of the finished diluted perfume inside your arm, wait 24 hours; skip if it itches, burns or reddens. Keep off eyes/broken skin."""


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
