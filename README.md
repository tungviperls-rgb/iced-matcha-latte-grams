[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/tungviperls-rgb/iced-matcha-latte-grams/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/tungviperls-rgb/iced-matcha-latte-grams/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

# The Perfect Iced Matcha Latte in Grams (v4)

An optimized v4 entry for the make.fun bounty: a short, simple,
fully weighed iced matcha latte recipe (matcha, water, sweetener,
milk, and ice in grams) with clear whisking and layering steps and
one temperature tip, kept within the 500-character / 500-byte gate.
Sixteen recipe variants competed internally in `main.py`; only the
winner is emitted.

v4 reverses v3's dense direction (salt, chilled glass, resting the
bowl on ice, melt-compensation maths at 489 characters). The winner
is a plain numbered recipe: five weighed ingredients, three steps
in the order you actually make it, and one tip. Accuracy is kept
where it counts: 3g ceremonial matcha to 150g cold whole milk
(1:50) stays vivid over 100g of ice, 8g sugar dissolves in the
warm matcha instead of sitting gritty in cold milk, and 75°C water
avoids the bitterness hotter water extracts.

## Run

```bash
python3 main.py
```

Writes the recipe to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(falling back to `/output`, then `./output`), prints it to stdout,
and asserts the character and byte counts stay within the gate.

Bounty: https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0
