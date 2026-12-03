import os

# Competition: One Pound, One Perfect Banana Cake
RECIPE = """Banana Butter Cake
A fine, plush crumb that smells of bananas sizzling in butter.
1 lb (453 g) each: all-purpose flour, soft unsalted butter, sugar, shelled eggs and peeled, very ripe bananas.
1. Heat oven to 325°F (165°C). Line two 9 x 5-inch loaf pans with parchment. Mash bananas; whisk eggs separately.
2. Beat butter and sugar 4 min until pale and fluffy. Beat in eggs a splash at a time.
3. Whisk flour with 2 tsp (8 g) baking powder and 1 tsp (6 g) fine salt. Fold in a third of the flour, half the mash; repeat, then fold in remaining flour.
4. Divide evenly; level tops. Bake on middle rack 60–75 min. Cool in pans 15 min, then on a rack.
Twists: Fold in 1 cup (110 g) toasted pecans, or reserve 2 tbsp (25 g) sugar, mix with 1 tsp (3 g) cinnamon and sprinkle on top before baking.
Tips: Pull when a center skewer has moist crumbs, not wet batter. Space pans apart so heat circulates. Use soft, black-speckled bananas that smell sweet before peeling."""


def main():
    entry = RECIPE + "\n"
    if not RECIPE.strip() or len(entry) > 1000:
        raise ValueError("Entry must be nonblank and at most 1000 characters.")

    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        file.write(entry)
    print(f"Wrote {path} ({len(entry)} characters)")


if __name__ == "__main__":
    main()
