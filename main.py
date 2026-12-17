"""Entry for The Perfect Iced Matcha Latte in Grams.

Writes one short UTF-8 recipe text (1-500 characters) to
/output/entry.txt. The recipe uses only ceremonial matcha, water,
milk, sweetener and ice, all measured in grams, with clear whisking
and layering steps and one specific temperature tip.

Balance note: the 4g matcha to 60g water ratio is a concentrated
shot that whisks smooth without lumps, and 180g cold milk is three
times that shot, so the matcha stays vivid while the milk softens
its edge. Whisking first, then building ice, milk and syrup in a
tall glass, then pouring the shot last over a spoon keeps the green
layer clean on top until the final stir.
"""

import os

LINES = [
    "Perfect Iced Matcha Latte",
    "4g ceremonial matcha",
    "60g water (75°C)",
    "180g cold whole milk",
    "12g simple syrup",
    "120g ice",
    "Sift matcha into a wide bowl. Add water and whisk fast in a W motion for 20 seconds until smooth and frothy, no lumps.",
    "Fill a tall glass with ice, add milk and simple syrup, stir once. Slowly pour matcha over the back of a spoon so it layers cleanly on top. Stir before drinking.",
    "Tip: Use 75°C water, never boiling; too-hot water makes matcha bitter.",
]

RECIPE = chr(10).join(LINES)


def validate(text):
    """Check the entry text obeys the 1-500 character gate."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) < 1 or len(text) > 500:
        raise ValueError("entry text must be 1-500 characters")
    return text


def write_entry(text):
    """Write the recipe to /output/entry.txt, falling back to cwd."""
    validate(text)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def main():
    path = write_entry(RECIPE)
    print(RECIPE)
    print("Wrote " + str(len(RECIPE)) + " characters to " + path)


if __name__ == "__main__":
    main()
