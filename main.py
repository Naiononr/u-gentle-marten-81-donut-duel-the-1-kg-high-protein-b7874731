#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe entry
(u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731).

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. Python 3.13, standard library only, fully deterministic:
the recipe is a fixed string in this source, no network, no randomness,
no time dependence.

Gate (per the kit's RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 1000 characters, not only white space. The recipe states exact amounts
of flour, yeast, sugar, eggs, milk, butter and salt, kneading, proofing and
frying steps with times and temperatures, two topping variations, and three
tips for donuts that are not greasy, rise fully and stay soft.

The file is written world-readable (mode 0644): the scorer must be able to
read it. Locally, MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

RECIPE = (
    "1kg High-Protein Donuts (makes 12): Mix 1kg high-protein flour, 14g "
    "instant yeast, 80g sugar, 12g salt. Warm 480ml milk to 35\u00b0C; whisk in 4 "
    "eggs and 80g melted butter. Combine and knead 12 min until smooth, "
    "elastic, and stretchy enough to pass the windowpane test. Cover; proof "
    "1 hr at 26\u00b0C until doubled. Punch down, roll 1.5cm thick, cut 9cm rings, "
    "rest 30 min until puffy. Fry in small batches in oil at 175\u00b0C, 90 sec "
    "per side, until golden brown. Drain on a rack. Toppings: (1) Vanilla "
    "glaze: 200g icing sugar, 60ml milk, 1 tsp vanilla; dip warm donuts. "
    "(2) Cinnamon sugar: 150g sugar, 2 tsp cinnamon; toss hot donuts. Tips: "
    "(1) Keep oil at 175\u00b0C \u2014 cooler oil soaks in and turns donuts greasy. "
    "(2) Do not over-proof; if rings collapse when lifted, they rose too "
    "long. (3) Rest the dough 10 min after kneading so the strong flour "
    "relaxes and donuts stay soft."
)

if not 1 <= len(RECIPE) <= 1000:
    raise SystemExit(f"recipe must be 1-1000 characters, got {len(RECIPE)}")
if not RECIPE.strip():
    raise SystemExit("recipe must not be only white space")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(RECIPE)
os.chmod(path, 0o644)
