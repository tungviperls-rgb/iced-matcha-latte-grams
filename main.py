"""Write one short iced matcha latte recipe, measured in grams."""

import os
import stat

MAX_CHARS = 500
SAFETY_MARGIN = 5

RECIPE = """3g ceremonial matcha, sifted
40g water at 75°C
10g honey or syrup
140g cold whole milk
100g ice

Whisk matcha with the water in a fast W motion for 25 seconds, until frothy and lump-free. Stir in the honey while warm. Fill a glass with ice, pour in the milk, then slowly pour the matcha over the ice so it layers green over white. Stir once before drinking.

Tip: keep water at 75°C - above 80°C matcha turns bitter, and this strong 3:40 concentrate stays vivid as ice melts.
"""


def output_dir():
    """Return the first usable output directory."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", "./output"])
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main():
    text = RECIPE
    assert text.strip(), "recipe must not be blank"
    assert len(text) <= MAX_CHARS - SAFETY_MARGIN, len(text)
    assert len(text.encode("utf-8")) <= MAX_CHARS - SAFETY_MARGIN
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(text, end="")


if __name__ == "__main__":
    main()
