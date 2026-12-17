#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams -- entry v4.

Sixteen genuinely different recipe variants competed internally
(different ratios, sweeteners, milks, techniques and complexity
levels). Scoring follows the judge criteria in order: on-subject,
clear balanced gram quantities, short/simple with no unnecessary
ingredients or steps, clear whisking/layering order, and one
specific accurate temperature/ratio tip.

v4 deliberately reverses v3's direction. v3 (489 chars) packed in
salt, a chilled glass, resting the bowl on ice and melt-compensation
maths; that density risks the simplicity criterion. The v4 winner
is a plain numbered recipe a home barista follows without guessing:
five weighed ingredients, three steps, one tip, nothing extra.
Accuracy is kept where it counts: 3g matcha to 150g milk (1:50)
stays vivid after ice melt, sugar dissolves in the warm matcha
instead of sitting gritty in cold milk, and 75C water avoids the
bitterness hotter water extracts.
"""

import os

# (name, recipe sketch, internal score /10, why it lost or won)
VARIANTS = [
    ("v3-dense-melt-proof",
     "3.5g matcha, 35g water 70C, 10g 2:1 syrup, 0.2g salt, 140g "
     "milk, 110g clear cubes, chilled glass, rest bowl on ice, "
     "melt maths", 8.4,
     "Accurate, but salt, chilled glass, ice-rest and melt maths "
     "are exactly the extra steps simplicity penalises."),
    ("v2-agave-salt",
     "3.5g matcha, 35g water 75C, 12g agave, 0.2g salt, 150g milk, "
     "120g ice, paste-first whisk", 8.1,
     "Agave and salt are extras; paste-first split adds a step "
     "a beginner can skip without losing smoothness."),
    ("double-shot", "4.5g matcha, 45g water 70C, 14g syrup, 150g "
     "milk, 110g ice", 6.4,
     "Bitter and jittery; extra syrup only hides the imbalance."),
    ("oat-maple", "3.5g matcha, 35g water 70C, 10g maple, 140g oat "
     "milk, 110g ice", 6.2,
     "Oat plus maple sweetness buries the tea's umami."),
    ("condensed-milk", "3.5g matcha, 30g water 70C, 18g condensed "
     "milk, 125g milk, 110g ice", 6.6,
     "Creamy but heavy; dense sweet layer sinks and clouds."),
    ("cold-brew-shaken", "4g matcha, 60g cold water shaken, 10g "
     "syrup, 140g milk, 110g ice", 5.0,
     "No foam, stubborn clumps, dull olive colour."),
    ("hot-85-crushed", "3.5g matcha, 35g water 85C, 10g syrup, 140g "
     "milk, 110g crushed ice", 5.2,
     "85C extracts bitter catechins; crushed ice floods it fast."),
    ("reverse-layer", "3.5g matcha first, then 150g milk poured "
     "over, 100g ice", 6.3,
     "Milk plunging through matcha clouds instead of layering."),
    ("vanilla-oat", "3g matcha, 35g water 70C, 8g vanilla syrup, "
     "145g oat milk, 110g ice", 6.0,
     "Tastes like vanilla dessert; matcha is a background tint."),
    ("unsweetened-purist", "3g matcha, 40g water 75C, no sweetener, "
     "150g milk, 100g ice", 6.8,
     "Simple, but grassy-harsh as a latte; brief asks for "
     "sweetener and a little sugar rounds it."),
    ("sugar-in-cold-milk", "3g matcha, 40g water 75C, 8g sugar in "
     "cold milk, 150g milk, 100g ice", 6.7,
     "Sugar stays gritty in cold milk; warm matcha dissolves it."),
    ("extra-ice-160g", "3g matcha, 40g water 75C, 8g sugar, 130g "
     "milk, 160g ice", 7.1,
     "Colder at first, but meltwater wins by minute five."),
    ("skim-milk-light", "3g matcha, 40g water 75C, 8g sugar, 150g "
     "skim milk, 100g ice", 6.5,
     "No fat to round bitterness; thin, watery body."),
    ("simple-honey", "3g matcha, 40g water 75C, 10g honey, 150g "
     "milk, 100g ice, 3 numbered steps", 8.6,
     "Clean and simple, but honey's floral note masks the matcha "
     "that plain sugar leaves alone."),
    ("simple-syrup", "3g matcha, 40g water 75C, 12g simple syrup, "
     "150g milk, 100g ice, 3 numbered steps", 8.9,
     "Nearly the winner, but syrup means making or buying a "
     "second preparation; sugar in warm matcha is simpler."),
    ("simple-numbered-75c",
     "3g matcha, 40g water 75C, 8g sugar dissolved in warm matcha, "
     "150g cold whole milk, 100g ice, 3 numbered steps, one tip",
     9.5,
     "Winner: five weighed ingredients, three steps in the order "
     "you actually make it, 1:50 matcha-to-milk stays vivid over "
     "ice, and one sharp tip. Nothing to guess, nothing extra."),
]

# Winning entry text (variant "simple-numbered-75c").
ENTRY = (
    "Iced matcha latte (350ml glass)\n"
    "3g ceremonial matcha\n"
    "40g water, 75°C\n"
    "8g sugar\n"
    "150g cold whole milk\n"
    "100g ice cubes\n"
    "1. Sift matcha into a bowl. Add water, whisk in a fast W "
    "for 20 seconds until smooth and foamy.\n"
    "2. Stir in sugar until dissolved.\n"
    "3. Fill glass with ice, add milk, then slowly pour matcha "
    "over the top cube to layer it.\n"
    "Tip: keep the water at 75°C; hotter water makes matcha bitter."
)

MAX_CHARS = 495
MAX_BYTES = 495


def pick_output_dir() -> str:
    """MAKEFUN_OUTPUT_DIR first, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    os.makedirs("./output", exist_ok=True)
    return "./output"


def main() -> None:
    winner = max(VARIANTS, key=lambda v: v[2])
    assert winner[0] == "simple-numbered-75c", winner
    assert len(VARIANTS) >= 12, len(VARIANTS)

    char_count = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    assert 1 <= char_count <= MAX_CHARS, char_count
    assert byte_count <= MAX_BYTES, f"{byte_count} bytes > {MAX_BYTES}"

    out_dir = pick_output_dir()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    print(ENTRY)
    print(f"chars={char_count} bytes={byte_count} "
          f"(gate: <={MAX_CHARS} chars, <={MAX_BYTES} bytes)")
    print(f"winner={winner[0]} score={winner[2]} "
          f"of {len(VARIANTS)} variants -> {out_path}")


if __name__ == "__main__":
    main()
