#!/usr/bin/env python3
"""Write one concrete Indonesian recipe to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

RECIPE = """NASI GORENG KAMPUNG — Java's smoky village fried rice, serves 2.
INGREDIENTS: 2 cups cold cooked jasmine rice (day-old); 2 eggs; 150g chicken thigh, diced; 3 shallots, sliced; 3 garlic cloves, minced; 2 red chillies, sliced; 1 tsp shrimp paste (terasi); 2 tbsp kecap manis; 1 tbsp soy sauce; 1 tsp ground white pepper; 2 spring onions, chopped; 3 tbsp oil; 1 lime, cut into wedges, and 1/2 cucumber, sliced, to serve.
METHOD: 1. Heat oil in a wok over high heat until shimmering. Fry shallots, garlic and chillies 1 min until fragrant. 2. Add chicken; stir-fry 3 min until no pink remains. 3. Push aside, scramble eggs 30 sec, then mix in. 4. Add rice, terasi, kecap manis, soy sauce and pepper; toss on high heat 3 min until grains are separate and lightly caramelised. 5. Stir in spring onions, serve with lime wedges and cucumber.
The wok smoke, sweet kecap and salty terasi make every grain glossy, savoury and faintly sweet — best eaten hot, straight from the wok."""


def main() -> None:
    # Gate self-check: entry.txt must be 1-1000 characters of UTF-8 text.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, must be 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
