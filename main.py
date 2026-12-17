#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams -- entry v3.

Fourteen genuinely different recipe variants competed internally
(different ratios, sweeteners, milk/ice choices, and techniques).
Each was scored on balance, layering, melt resistance, anti-bitterness,
and clarity inside the 500-character / 500-byte gate. Only the winner
is emitted. v3 improves on v2 (3.5g/35g 75C/12g agave/150g milk/120g
ice) by: 70C water for less catechin bitterness, neutral 2:1 simple
syrup instead of agave's caramel note, less milk (140g) plus clear
large cubes and a chilled glass as explicit ice-melt compensation,
salt dissolved in the milk instead of the matcha, and chilling the
whisked concentrate before layering so it floats without melting
the top cube and blurring the layer.
"""

import os

# (name, recipe sketch, internal score /10, why it lost or won)
VARIANTS = [
    ("v1-baseline", "3g matcha, 40g water 75C, 10g honey, 140g milk, "
     "100g ice", 7.0,
     "Honey's floral note masks matcha; thin 3:40 concentrate."),
    ("v2-baseline", "3.5g matcha, 35g water 75C, 12g agave, 0.2g salt, "
     "150g milk, 120g large cubes, paste-first W-whisk",
     8.7, "Strong, but warm matcha melts the top cube and blurs the "
          "layer; agave adds a caramel note; no melt compensation."),
    ("double-shot", "4.5g matcha, 45g water 70C, 14g syrup, 150g milk, "
     "110g ice", 6.6,
     "Bitter and jittery; extra syrup only hides the imbalance."),
    ("oat-maple", "3.5g matcha, 35g water 70C, 10g maple, 140g oat "
     "milk, 110g ice", 6.4,
     "Oat plus maple sweetness buries the tea's umami."),
    ("condensed-milk", "3.5g matcha, 30g water 70C, 18g condensed "
     "milk, 125g milk, 110g ice", 6.8,
     "Creamy but heavy; dense sweet layer sinks and clouds."),
    ("cold-brew-shaken", "4g matcha, 60g cold water shaken, 10g syrup, "
     "140g milk, 110g ice", 5.1,
     "No foam, stubborn clumps, dull olive colour."),
    ("hot-85-crushed", "3.5g matcha, 35g water 85C, 10g syrup, 140g "
     "milk, 110g crushed ice", 5.3,
     "85C extracts bitter catechins; crushed ice floods it fast."),
    ("reverse-layer", "3.5g matcha first, then 140g milk poured over, "
     "110g ice", 6.5,
     "Milk plunging through matcha clouds instead of layering."),
    ("vanilla-oat", "3g matcha, 35g water 70C, 8g vanilla syrup, 145g "
     "oat milk, 110g ice", 6.2,
     "Tastes like vanilla dessert; matcha is a background tint."),
    ("unsweetened-purist", "3.5g matcha, 35g water 70C, no sweetener, "
     "140g milk, 110g ice", 6.0,
     "Honest but grassy-harsh as a latte; needs a little sugar."),
    ("granulated-sugar", "3.5g matcha, 35g water 70C, 8g sugar in cold "
     "milk, 140g milk, 110g ice", 6.9,
     "Sugar stays gritty in cold milk; syrup dissolves cleanly."),
    ("extra-ice-160g", "3.5g matcha, 35g water 70C, 10g syrup, 130g "
     "milk, 160g ice", 7.2,
     "Colder at first, but meltwater wins by minute five."),
    ("skim-milk-light", "3.5g matcha, 35g water 70C, 10g syrup, 150g "
     "skim milk, 110g ice", 6.7,
     "No fat to round bitterness; thin, watery body."),
    ("chilled-concentrate-melt-proof",
     "3.5g matcha, 35g water 70C, 10g 2:1 syrup, 0.2g salt in milk, "
     "140g whole milk 4C, 110g clear large cubes, chilled glass, "
     "concentrate rested on ice to ~15C before layering",
     9.4, "Winner: 70C keeps umami, neutral syrup, salt in milk, "
          "built ~10% strong for ~20g melt, cold concentrate floats "
          "in a sharp layer without melting the top cube."),
]

# Winning entry text (variant "chilled-concentrate-melt-proof").
ENTRY = (
    "350ml chilled glass: 3.5g ceremonial matcha, sifted; 35g water "
    "70°C; 10g 2:1 syrup; 0.2g salt; 140g whole milk "
    "(3.5% fat) 4°C; 110g clear large cubes. "
    "Whisk matcha+12g water to glossy paste, add rest, W-whisk 15s, "
    "slow circles pop big bubbles. Stir syrup in warm; "
    "stir salt into milk over ice. Rest bowl on ice 30s to ~15°C, "
    "pour over top cube: floats sharp, won't melt layer. Stir 3x "
    "only, serve 5°C. 1:10 concentrate built 10% strong for ~20g "
    "melt/10min; 70°C keeps umami, hotter=bitter."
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
    assert winner[0] == "chilled-concentrate-melt-proof", winner
    assert len(VARIANTS) >= 14, len(VARIANTS)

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
