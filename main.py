"""A five-minute, high-protein snack bowl, written as one line.

The bowl tastes like a peanut butter cup: cold yogurt under a thin chocolate shell.
"""

import os
from pathlib import Path

RECIPE = (
    "Peanut-butter-cup bowl: swirl 2 tbsp peanut butter and honey into 1 cup cold Greek yogurt, "
    "pour on melted chocolate, rest 2 min till it cracks, add salted peanuts. 30g protein."
)


# Grams of protein per portion, rounded down from ordinary package labels.
PROTEIN = {"Greek yogurt": 21, "peanut butter": 7, "salted peanuts": 2}


def check(recipe: str) -> None:
    if len(recipe) > 180 or "\n" in recipe:
        raise SystemExit("the recipe has to be one line of at most 180 characters")
    missing = [food for food in PROTEIN if food not in recipe]
    if missing:
        raise SystemExit(f"counted but not in the bowl: {missing}")
    if f"{sum(PROTEIN.values())}g protein" not in recipe:
        raise SystemExit("the protein claim does not match the ingredients")


def main() -> None:
    check(RECIPE)
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    out.joinpath("entry.txt").write_bytes(RECIPE.encode())


if __name__ == "__main__":
    main()
