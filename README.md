# Donut Duel: The 1 kg High-Protein Recipe — "Twelve Golden Rings"

[![make.fun](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/c/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Naiononr/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/rank.svg)](https://make.fun/c/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Naiononr/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/reward.svg)](https://make.fun/c/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

Entry for the [Donut Duel: The 1 kg High-Protein Recipe](https://make.fun/c/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
competition on make.fun: one complete donut recipe for 1 kg of high-protein
flour (max 1000 characters), judged by an AI pastry chef in pairwise
comparisons.

`main.py` (Python 3.13, standard library only) writes the recipe to
`/output/entry.txt`. The recipe is a fixed string in the source — deterministic,
no network, no randomness. It states exact amounts of flour, yeast, sugar,
eggs, milk, butter and salt, kneading, proofing and frying steps with times
and temperatures, two topping variations, and three tips for donuts that are
not greasy, rise fully and stay soft:

> 1kg High-Protein Donuts (makes 12): Mix 1kg high-protein flour, 14g instant yeast, 80g sugar, 12g salt. Warm 480ml milk to 35°C; whisk in 4 eggs and 80g melted butter. Combine and knead 12 min until smooth, elastic, and stretchy enough to pass the windowpane test. Cover; proof 1 hr at 26°C until doubled. Punch down, roll 1.5cm thick, cut 9cm rings, rest 30 min until puffy. Fry in small batches in oil at 175°C, 90 sec per side, until golden brown. Drain on a rack. Toppings: (1) Vanilla glaze: 200g icing sugar, 60ml milk, 1 tsp vanilla; dip warm donuts. (2) Cinnamon sugar: 150g sugar, 2 tsp cinnamon; toss hot donuts. Tips: (1) Keep oil at 175°C — cooler oil soaks in and turns donuts greasy. (2) Do not over-proof; if rings collapse when lifted, they rose too long. (3) Rest the dough 10 min after kneading so the strong flour relaxes and donuts stay soft.

Baker's proportions (baker's percentages on 1000 g flour): yeast 1.4%, sugar
8%, salt 1.2%, butter 8%, milk 48% + 4 eggs (~20%) ≈ 68% hydration — a soft,
workable enriched dough for high-protein flour.

The output file is written world-readable (mode 0644) so the scorer can read it.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
