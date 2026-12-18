#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards (u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9).

One recipe card, 1000 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    'Midnight Pantry Rescue: 3-Minute Garlic Butter Noodles (serves 1)\nIngredients: 100 g spaghetti (or any pasta), 2 tbsp butter, 1 tbsp olive oil, 2 cloves garlic (or 1/2 tsp garlic powder), 1 tsp soy sauce, 1 tbsp grated parmesan or 2 tbsp crushed peanuts, pinch of chili flakes, black pepper.\nMethod: 1. Boil pasta in salted water 9-10 min; save 1/4 cup pasta water. 2. Melt butter with oil over low heat 2 min; add garlic, cook 30 s, never let it brown. 3. Toss pasta into the pan with the pasta water and soy sauce; stir 30 s until glossy. 4. Finish with cheese or peanuts, chili and pepper.\nRatios: per 100 g pasta use 2 tbsp fat, 1 tbsp sauce, 1/4 cup water.\nPro tip: blooming the garlic in warm oil, not cold butter, is what turns cupboard staples into a dish that tastes deliberate.'
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
