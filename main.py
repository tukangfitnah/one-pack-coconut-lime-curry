#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl: write the coconut-lime curry
instant noodle recipe to /output/entry.txt.

Stdlib only, no network, deterministic. The recipe is one fixed text:
a single pack of chicken instant noodles upgraded with a coconut milk
and curry broth boost, shredded chicken, bean sprouts, a 6.5-minute egg,
fried shallots and krupuk; 991 characters of plain ASCII, written with
no trailing newline. Noodles cook in plain water, not in the broth,
so they finish al dente instead of swelling soggy in the soup.
"""

import os

RECIPE = (
    "COCONUT-LIME CURRY NOODLES (1 pack)\n"
    "1 pack chicken noodles + seasoning, 100ml coconut milk, 1 tsp curry powder, 1/2 tsp turmeric, 1 tsp chilli flakes, 1 clove garlic (minced), 1 tsp grated ginger, 1 tbsp oil, 1 lime, 80g cooked chicken, 1 egg, 40g bean sprouts, 1 spring onion (sliced), 1 tbsp fried shallots, 1 krupuk.\n"
    "1. Boil water; cook egg 6.5 min, cool in water, peel, halve.\n"
    "2. Boil 500ml water; cook noodles 2 min, drain, rinse.\n"
    "3. Heat oil on medium; fry garlic, ginger and spices 30 sec.\n"
    "4. Add 350ml water, half the seasoning, coconut milk; simmer 2 min, no hard boil.\n"
    "5. Add noodles and chicken; simmer 1 min.\n"
    "6. Serve in broth with egg, sprouts, spring onion, shallots, krupuk; lime over.\n"
    "Variations: (1) Tom yum: 1 tbsp tom yum paste for curry powder. (2) Veggie: 80g tofu + 40g mushrooms for chicken.\n"
    "Tips: Rich, not salty: half the seasoning suffices, coconut milk carries salt. Balanced: lime last lifts fat. Not soggy: noodles cook apart from broth, 1 min in, serve at once."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe length {len(text)} out of the 1-1000 range")
    if not text.strip():
        raise SystemExit("recipe is blank")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
