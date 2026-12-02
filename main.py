#!/usr/bin/env python3
"""Entry for make.fun bounty u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.

The Midnight Toast Recipe Contest.

One slice of bread, four pantry ingredients: salted butter, crunchy
peanut butter, honey and chilli flakes. The inventive hook is the
sweet-heat crunch — warm honey ribbons over thick peanut butter with
a scatter of chilli flakes on dark, buttery toast, salty, sweet and
just spicy enough to wake you up at midnight. Five steps, no special
equipment, ready in three minutes flat.

This program writes that recipe to entry.txt. No network, no
randomness, no timestamps: running it twice writes identical bytes.
"""

import os
from pathlib import Path

RECIPE = (
    "MIDNIGHT HONEY-CHILLI CRUNCH TOAST\n"
    "\n"
    "1 thick slice white bread + 1 tbsp salted butter, 1 tbsp crunchy "
    "peanut butter, 1 tsp honey, pinch of chilli flakes.\n"
    "\n"
    "1. Toast the bread deep golden, crisp at the edges.\n"
    "2. Butter it at once, melting into every crumb.\n"
    "3. Spread peanut butter thick, edge to edge.\n"
    "4. Drizzle honey in ribbons; scatter chilli flakes.\n"
    "5. Eat it warm, before anyone wakes.\n"
    "\n"
    "VARIATIONS: Swap honey for strawberry jam; swap peanut butter for "
    "chocolate spread, skip the chilli.\n"
    "\n"
    "TIP: Warm the peanut butter 10 seconds so it spreads like silk. "
    "Toast dark — the crunch carries the honey."
)


def output_dir() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    # The gate requires 1 to 600 characters of non-blank UTF-8 text.
    # Fail loudly here rather than ever submitting an invalid entry.
    text = RECIPE.strip()
    if not 1 <= len(text) <= 600:
        raise ValueError(f"recipe is {len(text)} characters, must be 1-600")
    out = output_dir() / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
