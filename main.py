"""Entry for The Perfect Iced Matcha Latte in Grams.

Writes one short UTF-8 recipe text (1-500 characters) to
/output/entry.txt. The recipe uses only ceremonial matcha,
water, sweetener, milk and ice, all measured in grams,
with clear whisking and layering steps and one tip.

The rescue recipe fixes the small accuracy points a home
barista notices. Sweetener goes into the warm whisked
matcha so it actually dissolves instead of sinking in cold
milk, the steps are numbered in making order, and the
single tip carries both the 1-to-15 ratio and the 75C
temperature with the reason: concentrated enough to survive
melting ice, never bitter. Gram amounts stay balanced, 4g
matcha against 180g milk. Revised after a first read: the
spoon pour stays in step 3, because the clean green layer
is what makes the glass look like the recipe promised.
"""

import os

LINES = [
    "Iced Matcha Latte (1 glass)",
    "4g ceremonial matcha",
    "60g water at 75C",
    "10g honey or sugar",
    "180g cold milk",
    "120g ice",
    "1. Sift matcha into a bowl, add water and sweetener, whisk fast in a W for 20 seconds until frothy, no lumps.",
    "2. Fill a tall glass with ice and pour in the milk.",
    "3. Pour matcha slowly over the back of a spoon so it layers on top; stir before drinking.",
    "Tip: whisk 1 part matcha to 15 parts water at 75C - concentrated enough to stay vivid as the ice melts, never bitter like boiling water.",
]

ENTRY = chr(10).join(LINES)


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
    path = write_entry(ENTRY)
    print(ENTRY)
    print("Wrote " + str(len(ENTRY)) + " characters to " + path)


if __name__ == "__main__":
    main()
