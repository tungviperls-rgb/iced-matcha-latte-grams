[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/tungviperls-rgb/iced-matcha-latte-grams/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/tungviperls-rgb/iced-matcha-latte-grams/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

# The Perfect Iced Matcha Latte in Grams (v3)

An optimized v3 entry for the make.fun bounty: a fully weighed iced
matcha latte recipe (matcha, water, sweetener, milk, and ice in grams)
with whisking and layering technique plus temperature/ratio tips,
kept within the 500-character / 500-byte gate. Fourteen recipe
variants competed internally in `main.py`; only the winner is emitted.

Improvements over v2: 70°C water (less bitterness than 75°C), neutral
2:1 simple syrup instead of agave, 140g whole milk (3.5% fat) with
110g clear large cubes and a chilled glass as explicit ice-melt
compensation (built 10% strong for ~20g melt in 10 minutes), salt
dissolved in the milk instead of the matcha, and the whisked
concentrate rested on ice to ~15°C before layering so it floats in a
sharp layer without melting the top cube. Serving target 5°C.

## Run

```bash
python3 main.py
```

Writes the recipe to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(falling back to `/output`, then `./output`), prints it to stdout,
and asserts the character and byte counts stay within the gate.

Bounty: https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0
