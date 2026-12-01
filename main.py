#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes one complete upgraded instant-noodle recipe to /output/entry.txt.

The recipe: one single pack of instant noodles, lifted with a miso-butter
black-garlic broth boost, seared pork belly, mushrooms, spinach, a soft
6.5-minute egg and crisp toppings — exact amounts, timed steps with heat
levels, two variations and three tips, all inside the 1-1000 gate.

Deterministic: no randomness, no clock, no network, no environment input.
The same bytes come out on every run.
"""

import os
import sys

RECIPE = (
    "Miso-butter black-garlic ramen, one pack upgraded.\n"
    "Broth boost: 1 tsp white miso, 1 tsp butter, 1 tsp sesame oil, "
    "1/2 tsp black garlic oil, 1 tsp rice vinegar, 1/2 tsp chilli crisp.\n"
    "Protein: 80 g sliced pork belly, seared 2 min a side on high heat.\n"
    "Vegetables: 60 g sliced mushrooms, 40 g spring onion, 1 handful spinach.\n"
    "Egg: 1 soft egg, boiled 6.5 min, halved.\n"
    "Toppings: 1 tsp sesame seeds, 1 sheet nori, chilli crisp.\n"
    "Steps: 1. Boil 500 ml water; cook noodles 2 min, drain, keep 100 ml. "
    "2. Melt butter on medium heat; fry pork and mushrooms 3 min. "
    "3. Stir miso, sesame oil, vinegar, chilli crisp and the sachet into "
    "the water; simmer 1 min. 4. Pour over noodles; top with pork, spinach, "
    "egg, onions, sesame, nori.\n"
    "Variations: (1) Veggie: swap pork for 100 g fried tofu, add sweetcorn. "
    "(2) Spicy: add 1 tsp gochujang, 30 g kimchi.\n"
    "Tips: (1) Cook noodles separately so broth stays rich, not starchy. "
    "(2) Add vinegar last, off heat, to keep it bright. "
    "(3) Eat at once: noodles go soggy in 5 min."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

REQUIRED_SECTIONS = (
    "Broth boost",
    "Protein",
    "Vegetables",
    "Egg",
    "Toppings",
    "Steps",
    "Variations",
    "Tips",
)


def validate_recipe(text):
    """Check the recipe against the competition gate and the brief.

    Gate: UTF-8 text, 1 to 1000 characters, not only white space.
    Brief: exact amounts for broth boost, protein, vegetables, egg and
    toppings; cooking steps with times and heat; two variations; three tips.
    Returns a list of problems (empty means valid).
    """
    problems = []
    if not text.strip():
        problems.append("recipe is empty or only white space")
    if not 1 <= len(text) <= 1000:
        problems.append(
            "recipe is %d characters, outside the 1-1000 gate" % len(text)
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("recipe is not valid UTF-8 text: %s" % exc)
    for section in REQUIRED_SECTIONS:
        if section not in text:
            problems.append("missing required section: %s" % section)
    if "min" not in text:
        problems.append("steps carry no times (no 'min')")
    if "heat" not in text:
        problems.append("steps name no heat level")
    if text.count("Variation") < 1 or "(1)" not in text or "(2)" not in text:
        problems.append("fewer than two variation ideas")
    if text.count("Tip") < 1 or "(3)" not in text:
        problems.append("fewer than three tips")
    if "pack" not in text.lower():
        problems.append("recipe does not say it upgrades one pack")
    return problems


def main():
    problems = validate_recipe(RECIPE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH) or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(RECIPE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
