"""Validate the 35g protein taco bowl and write its exact UTF-8 text."""

import os
from pathlib import Path
import re


RECIPE = (
    "Cheesy taco bowl: soft-scramble 3 eggs in butter with sharp cheddar, "
    "pile onto hot black beans, spoon on cold salsa, crush salty tortilla "
    "chips on top, squeeze lime. 35g protein."
)
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_CHARACTERS = 180
PROTEIN_GRAMS = {
    "3 eggs": 19,
    "sharp cheddar": 7,  # 1 oz
    "black beans": 7,  # Half a cup
    "tortilla chips": 2,  # 1 oz
}


def validate_recipe(recipe: str) -> None:
    if not 1 <= len(recipe) <= MAX_CHARACTERS or not recipe.strip():
        raise SystemExit("Recipe must contain 1–180 characters and not be blank.")
    for ingredient in PROTEIN_GRAMS:
        if ingredient not in recipe:
            raise SystemExit(f"Recipe is missing protein ingredient: {ingredient}.")
    claims = re.findall(r"\b(\d+)g protein\b", recipe)
    total = sum(PROTEIN_GRAMS.values())
    if len(claims) != 1 or int(claims[0]) != total:
        raise SystemExit(f"Recipe must state exactly one protein claim of {total}g protein.")


def write_entry() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILENAME).write_bytes(RECIPE.encode("utf-8"))


def main() -> None:
    validate_recipe(RECIPE)
    write_entry()


if __name__ == "__main__":
    main()
