"""Write the winning 2 AM three-ingredient snack recipe to /output/entry.txt.

Deterministic: no input, no network, no randomness. Always writes the same
251-character recipe.
"""

import os

ENTRY = """The 2 AM Meltdown

Ingredients: 1 flour tortilla, a handful of shredded cheese, hot sauce.

Lay the cheese on half the tortilla and fold it over. Microwave 60 seconds until melty. Splash hot sauce inside, fold again, and eat it standing over the sink."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
