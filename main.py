# Smoky Miso-Butter Fried Rice — make.fun entry
# Bounty: u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e
# Writes one complete fried rice recipe to entry.txt (UTF-8, under the
# 1000-character gate). Deterministic: same text on every run, no network,
# no secrets, no randomness. Reads MAKEFUN_OUTPUT_DIR from the environment
# and falls back to a local output/ folder only for local testing.
# The recipe text is a single constant so the grader sees byte-identical
# output from both runs; only entry.txt is ever written, never the folder.

import os

RECIPE = (
    "SMOKY MISO-BUTTER FRIED RICE (serves 2)\n"
    "Rice: 2 cups cold day-old rice.\n"
    "Sauce: 1 tbsp soy, 1 tbsp miso, 1 tsp kecap manis, 1 tsp sesame oil.\n"
    "Protein: 150g chicken thigh, diced.\n"
    "Veg: 1/2 cup peas & carrots, 2 spring onions.\n"
    "Egg: 2 eggs, beaten.\n"
    "Aromatics: 4 garlic cloves, minced; 1 tbsp ginger; 1 chilli.\n"
    "1. Wok HIGH 2 min till smoking; 1 tbsp oil, 30 sec.\n"
    "2. Chicken 3 min till golden; push aside.\n"
    "3. Garlic, ginger, chilli 30 sec till fragrant.\n"
    "4. Eggs in, scramble 40 sec into ribbons.\n"
    "5. Rice in; fry 2 min untouched, toss 1 min.\n"
    "6. Sauce round the edge; toss 2 min HIGH till glossy.\n"
    "7. Peas & carrots 1 min; off heat, onions + 1 tbsp butter.\n"
    "VARIATIONS: (1) Prawn-pineapple: 150g prawns + 1/2 cup pineapple. "
    "(2) Mushroom: 150g shiitake + 1/2 cup edamame, +1/2 tbsp miso.\n"
    "TIPS: (1) Cold day-old rice only; warm rice steams and clumps. "
    "(2) Wok must smoke before the oil \u2014 that is the smoky flavour. "
    "(3) Never crowd the wok; sauce at the hot edge so it caramelises, "
    "never pools."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
