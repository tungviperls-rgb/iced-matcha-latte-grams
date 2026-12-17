#!/usr/bin/env python3
"""Write a short iced matcha latte recipe (in grams) to entry.txt."""

import os
import sys
from pathlib import Path

RECIPE = """Iced Matcha Latte (1 glass)
3g ceremonial matcha
30g water, 75°C
10g honey
150g cold milk
120g ice

1. Sift matcha, whisk with 15g water to a glossy paste (no dry
pockets); whisk in remaining 15g water and honey until foamy.
2. Fill a 350ml glass with ice, then add the milk.
3. Pour matcha slowly onto the top ice cube so it sheets over
the milk in layers. Stir before drinking.

Tip: 75°C water keeps matcha sweet and vivid; boiling water
makes it bitter and dull.
"""


def main() -> None:
    if len(sys.argv) > 1:
        out_dir = Path(sys.argv[1])
    else:
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = RECIPE.strip()
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)
    print(f"\nchars={len(text)} bytes={len(text.encode('utf-8'))}")


if __name__ == "__main__":
    main()
