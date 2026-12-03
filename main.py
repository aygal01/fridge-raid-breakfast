"""Fridge Raid Breakfast: print one complete student recipe.

Writes the recipe to stdout and to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output). Standard library only.
The recipe text is kept inside the competition's 1-1000 character gate.
"""

import os

RECIPE = """Golden Fridge-Raid Power Scramble

Fluffy eggs folded with creamy yogurt and melted cheddar, garlicky spinach on the side, piled onto hot buttered toast. Ten minutes, one pan, zero fuss.

Ingredients (1 serving):
- 2 eggs
- 100 g Greek yogurt
- 30 g mature cheddar, grated
- 50 g frozen spinach
- 1 slice of bread
- 1 tsp butter or oil
- Salt, black pepper and a pinch of chilli flakes

Steps:
1. Melt the butter in a pan over medium heat, tip in the spinach and cook for 2 minutes until wilted, then season well.
2. Whisk the eggs with the yogurt, salt and pepper until smooth and pale.
3. Pour the eggs into the pan and stir gently for 2 minutes until just set and creamy.
4. Take the pan off the heat and fold in the cheddar until melted and glossy.
5. Toast the bread, pile the scramble on top, scatter over the chilli flakes and eat at once.

Protein: about 35 g per serving. Time: 10 minutes. Washing up: one pan, one bowl."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
