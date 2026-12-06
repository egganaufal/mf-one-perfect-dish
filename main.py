#!/usr/bin/env python3
"""One Perfect Dish: Ayam Goreng Lengkuas.

Writes one concrete Indonesian recipe to /output/entry.txt.
Deterministic: the same bytes on every run, no network, no input.
"""

import os

RECIPE = """AYAM GORENG LENGKUAS
Galangal fried chicken from Sunda, West Java. Golden, shatteringly crisp, fragrant with galangal and lemongrass. Serves 4. Prep 15 min, cook 30 min.

Ingredients:
- 1 kg chicken, cut into 8 pieces
- 150 g galangal, peeled and grated
- 5 garlic cloves, 3 shallots
- 2 tsp ground turmeric, 1 tsp ground coriander
- 2 lemongrass stalks, bruised; 3 salam leaves
- 1 tsp salt, 1 tsp palm sugar
- 300 ml water; oil for deep-frying

Steps:
1. Blend galangal, garlic, shallots, turmeric and coriander to a paste.
2. Rub the paste, salt and palm sugar into the chicken.
3. Add lemongrass, salam and water; simmer 20 min on medium heat until the liquid is nearly gone.
4. Lift out the chicken, leaving the spiced crumbs in the pan.
5. Deep-fry the chicken in hot oil until deep golden, 3-4 min a side.
6. Fry the leftover crumbs until crisp, 1-2 min, and scatter over the chicken.
7. Serve hot with steamed rice, sambal and cucumber."""

# Fixed output path: the harness mounts /output, so the recipe lands there on every run.
OUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
