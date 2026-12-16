#!/usr/bin/env python3
"""Kitchen Bleu: a simple inspired-by perfume recipe in grams."""
import os

ENTRY = """Kitchen Bleu, 30 g, 20% oils. Weigh on a 0.1 g scale into amber glass:
Top: lemon 1.2 g, mint 0.2 g.
Heart: grapefruit 1.4 g, ginger 0.4 g.
Base: cedarwood 1.5 g, sandalwood 0.9 g, incense 0.4 g.
Oils 6.0 g + perfumer's alcohol 24.0 g = 30.0 g.
Stage 1: base + heart only; cap, rest 24 hours so woods marry grapefruit-ginger. Stage 2: add top, then alcohol in three parts, swirling 20 seconds each. Label date.
Bright lemon-mint flash, dry grapefruit heart, cedar-sandalwood trail, incense only for depth: never sweet, never smoky.
Macerate 21 days dark/cool; shake daily week one, twice weekly after. Strip-test days 7, 14, 21. If cloudy: chill overnight, coffee-filter, rest 48 hours. Wear 2 sprays.
Patch test: dab finished diluted perfume inside arm, wait 24 hours; skip if it itches, burns or reddens. Keep off eyes/broken skin."""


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
