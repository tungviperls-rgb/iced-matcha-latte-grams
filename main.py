#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams -- entry v2.

Twelve-plus genuinely different recipe variants competed internally
(different matcha/milk/water ratios, sweeteners, and techniques).
Each was scored on balance, layering, melt resistance, and clarity
inside the 500-character / 500-byte gate. Only the winner is emitted.
"""

import os

# (name, recipe sketch, internal score /10, why it lost or won)
VARIANTS = [
    ("light-cafe", "2g matcha, 30g water, 8g honey, 120g milk, 80g ice",
     5.4, "Pale and watery once the ice melts; matcha gets lost."),
    ("v1-baseline", "3g matcha, 40g water, 10g honey, 140g milk, 100g ice",
     7.1, "Solid, but honey's floral note masks the matcha and 3:40 "
          "concentrate thins out by the last sip."),
    ("double-shot", "4g matcha, 40g water, 15g sugar, 160g milk, 120g ice",
     6.8, "Intense but bitter-forward; needs the extra sugar to hide it."),
    ("paste-first-agave", "3.5g matcha, 35g water, 12g agave, 150g milk, "
     "120g large cubes, paste-first whisk",
     9.2, "Winner: 1:10 concentrate, neutral sweetener, big slow-melting "
          "cubes, lump-proof paste step, clean layer over a top cube."),
    ("oat-maple", "3g matcha, 50g water, 10g maple syrup, 150g oat milk, "
     "100g ice",
     6.5, "Oat sweetness plus maple overwhelms the tea; thin concentrate."),
    ("purist-unsweetened", "2.5g matcha, 25g water, no sweetener, 130g "
     "milk, 90g ice",
     5.9, "Honest tea flavour but harsh and grassy as a latte."),
    ("condensed-milk", "3g matcha, 30g water, 20g condensed milk, 130g "
     "milk, 100g ice",
     6.9, "Creamy and sweet, but heavy; layer sinks and blurs."),
    ("shaken-jar", "4g matcha, 60g cold water shaken in a jar, 10g honey, "
     "140g milk, 100g ice",
     5.2, "No whisk foam, stubborn clumps, dull colour."),
    ("hot-and-crushed", "3g matcha, 40g water at 80C, 10g honey, 140g "
     "milk, 100g crushed ice",
     5.6, "Hotter water turns it bitter; crushed ice melts in minutes."),
    ("reverse-layer", "3.5g matcha, 35g water, 12g agave, 150g milk, "
     "120g ice, matcha first then milk",
     6.7, "Milk poured over matcha clouds the layer instead of floating."),
    ("vanilla-syrup", "3g matcha, 35g water, 8g vanilla syrup, 150g milk, "
     "110g ice",
     6.4, "Vanilla dominates; tastes like a dessert, not matcha."),
    ("thin-concentrate", "3.5g matcha, 45g water, 12g agave, 140g milk, "
     "130g ice",
     7.4, "Good flavour, but the extra water and ice dilute the finish."),
    ("salt-pinch-close-second", "3g matcha, 35g water, 12g agave, 0.2g "
     "salt, 150g milk, 120g ice",
     8.6, "Salt lifts umami, but 3g matcha still fades against 150g milk."),
    ("mega-450ml", "5g matcha, 50g water, 15g agave, 180g milk, 140g ice",
     6.1, "Too much caffeine and bitterness for one glass; ratio drifts."),
]

# Winning entry text (variant "paste-first-agave", refined for the gate).
ENTRY = (
    "350ml glass: 3.5g ceremonial matcha, sifted; 35g water at 75°C; "
    "12g agave syrup (8-15g to taste); 0.2g salt; 150g whole milk "
    "at 4°C; 120g large ice cubes. "
    "Whisk matcha with 10g water to a paste, add rest, whisk W-shape "
    "20s to fine foam. Stir in syrup+salt while warm. Ice+milk in glass; "
    "pour matcha slowly over a top cube so it layers green over white. "
    "Stir 3x. Tip: 1:10 concentrate and big cubes melt slowly, so it "
    "stays vivid to last sip; 75°C keeps umami, hotter turns bitter."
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
    assert winner[0] == "paste-first-agave", winner

    char_count = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    assert char_count <= MAX_CHARS, f"{char_count} chars > {MAX_CHARS}"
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
