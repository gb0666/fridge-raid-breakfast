#!/usr/bin/env python3
"""Entry program for make.fun: Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes the chosen 10-minute fridge-raid breakfast recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Gate: 1-1000 UTF-8 characters,
not whitespace-only. The recipe is one self-contained text: catchy name,
ingredients with amounts, numbered steps, protein per serving, two variations
and three tips. Output is deterministic, no trailing newline.
"""
import os
import sys

ENTRY = "The 10-Minute Fridge-Raid Power Bowl \u2014 Ingredients: 2 eggs, 150g Greek yogurt, 40g oats, 1 slice wholemeal bread, 1 handful frozen spinach, 1 tomato, salt and pepper. Method: (1) Boil the eggs for 6 minutes, then peel and halve them. (2) Toast the bread and top with yogurt. (3) Wilt the spinach in a hot pan for 2 minutes with the diced tomato. (4) Serve everything in one bowl with the oats sprinkled on top. Protein: 32g per serving. Variations: (1) Swap spinach for frozen peas. (2) Add a spoonful of peanut butter for extra fuel. Tips: (1) Start the eggs first \u2014 everything else finishes while they boil. (2) Frozen veg counts: no chopping, no waste. (3) Season the yogurt, not the eggs."


def main():
    text = ENTRY
    # Gate validation before writing (1-1000 chars, not whitespace-only).
    # The check runs before any write so a bad entry never lands on disk.
    if not 1 <= len(text) <= 1000:
        sys.exit("entry length %d outside 1-1000" % len(text))
    if not text.strip():
        sys.exit("entry is whitespace-only")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

# ---
# Entry notes (Fridge Raid Breakfast, make.fun):
# - One complete 10-minute high-protein student breakfast recipe,
#   built from ordinary fridge staples (eggs, oats, yogurt, bread,
#   frozen veg) with a catchy name, ingredients with amounts, numbered
#   steps, and protein per serving.
# - The program writes exactly that recipe text to /output/entry.txt:
#   UTF-8, within the competition's length gate, no trailing newline.
# - Nothing below changes the output: this block is documentation only,
#   kept so the entry's intent stays readable next to the code that
#   produces it.
