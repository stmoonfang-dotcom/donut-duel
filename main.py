#!/usr/bin/env python3
"""Palm Sugar & Toasted Coconut Donuts — make.fun entry.

Writes one complete, beginner-proof donut recipe (exact amounts, timed
method with temperatures, and a glaze) to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``). Standard
library only; no input files, no network.
"""

import os
from pathlib import Path

RECIPE = """Palm Sugar & Toasted Coconut Donuts (makes 8)

Dough: 300 g bread flour, 7 g instant yeast, 40 g caster sugar, 4 g fine salt, 120 ml warm whole milk (40°C), 1 large egg, 30 g soft unsalted butter.
Glaze: 100 g palm sugar, 30 ml water, 60 g toasted desiccated coconut, pinch of salt.

1. Whisk flour, yeast, sugar, salt. Add milk and egg; knead 8 min until smooth. Work in butter; knead 3 min until elastic and it passes the windowpane test.
2. Cover; rise 60 min in a warm spot until doubled in size.
3. Roll dough 1.5 cm thick; cut 8 rings (8 cm cutter, 3 cm hole). Rest 30 min until puffy.
4. Heat 5 cm oil in a deep pan to 175°C. Fry 60-90 sec per side until deep golden. Drain on paper.
5. Melt palm sugar with water and salt 2 min until syrupy. Cool donuts 5 min, dip tops, sprinkle coconut. Eat warm.

Tip: below 170°C the donuts soak up oil; above 180°C they brown before the centre cooks. In a cold kitchen, let step 2 rise 75 min."""


def output_path() -> Path:
    """Resolve the entry file location, creating the directory if needed."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    target = output_path()
    # No trailing newline: the gate counts characters (1-1000).
    target.write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
