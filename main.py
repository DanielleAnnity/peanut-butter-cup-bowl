"""Write the chosen snack recipe as exact UTF-8 bytes."""

import os
from pathlib import Path
import re


RECIPE = (
    "Peanut-butter-cup bowl: swirl 2 tbsp peanut butter and honey into "
    "1 cup cold Greek yogurt, pour on melted chocolate, rest 2 min till "
    "it cracks, add salted peanuts. 30g protein."
)
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_CHARACTERS = 180
PROTEIN_GRAMS = {
    "Greek yogurt": 21,
    "peanut butter": 7,
    "salted peanuts": 2,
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
