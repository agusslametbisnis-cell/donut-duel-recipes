"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

The recipe is a complete, beginner-friendly pandan gula melaka donut
recipe: exact ingredient amounts, a step-by-step method with times and
temperatures, and a matching glaze.
"""

import os

RECIPE = 'Pandan Gula Melaka Donuts — makes 12\n\nDough: 300 g bread flour, 7 g instant yeast, 40 g caster sugar, 5 g fine salt, 1 large egg, 120 ml warm whole milk (40°C), 1 tsp pandan extract, 30 g soft unsalted butter, oil for frying.\n\nGlaze: 100 g gula melaka (palm sugar), chopped; 60 ml coconut milk; a pinch of salt; 2 tbsp toasted desiccated coconut.\n\n1. Whisk flour, yeast, sugar and salt. Add egg, milk and pandan; mix to a shaggy dough. Knead in the butter, 8 minutes, until smooth and elastic.\n2. Cover and prove 60 minutes in a warm place until doubled.\n3. Roll to 1.5 cm thick on a floured surface. Cut 12 rings with an 8 cm cutter and a 2.5 cm hole. Re-roll the scraps once.\n4. Prove the cut rings 30 minutes until puffy.\n5. Heat oil to 175°C. Fry 3 at a time, 60–90 seconds per side, until deep golden. Drain on paper towels.\n6. Melt the gula melaka with the coconut milk and salt over low heat, 3 minutes, until glossy. Dip warm donuts, sprinkle coconut, serve warm.'

def main():
    # Scorer gate: UTF-8 text of 1 to 1000 characters, not only white
    # space. Fail loudly here rather than score Valid=0.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} characters"
    assert RECIPE.strip(), "recipe must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
