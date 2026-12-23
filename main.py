"""Santal 33 at the Kitchen Table: a beginner DIY perfume recipe.

Writes one beginner perfume recipe, inspired by the publicly known notes
of Le Labo Santal 33, to /output/entry.txt. The recipe gives grams per
ingredient for a 100 g batch, simple mixing and maceration steps, a curing
time, and a clear patch-test safety warning.
"""

import os

RECIPE = """Santal 33 at the Kitchen Table: Beginner DIY Perfume (100 g batch)

Ingredients, weighed for one 100 g batch:
- Perfumer's alcohol: 70 g
- Sandalwood oil: 8 g
- Cedarwood oil: 4 g
- Ambrox: 2 g
- Iris absolute: 3 g
- Violet leaf absolute: 2 g
- Papyrus oil: 2 g
- Cardamom oil: 3 g
- Leather accord: 6 g
"""

STEPS = """
Steps:
1. Weigh every oil into a clean glass bottle.
2. Pour in the alcohol, cap the bottle, and shake gently for 30 seconds.
3. Macerate in a cool, dark cupboard for 4 weeks, shaking once a week.
4. Strain through a coffee filter into a spray bottle, then rest 2 more days before wearing.

Patch test: dab one drop on your inner forearm and wait 24 hours before wider use. Stop if the skin reddens or itches.
"""


def main():
    text = (RECIPE + STEPS).strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
