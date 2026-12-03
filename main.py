#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - make.fun entry.

Writes the recipe to the hardcoded artifact path /output/entry.txt.
"""

import os

ENTRY = """THE ONE-POUND BANANA CAKE from my grandmother's Manchester kitchen — ruined twice (yellow bananas; no rest) before the third sang.

1 lb (454 g) each: self-raising flour, softened butter, caster sugar, eggs (4 large), very ripe bananas (3-4, skins black). Plus 1 tsp baking powder, pinch of salt, 1 tsp vanilla.

Heat oven to 170 C (325 F). Butter and line a 900 g tin. Cream butter and sugar 3 min until pale. Beat in eggs one at a time, then banana and vanilla. Fold in flour, baking powder and salt; stop when no streaks remain. Bake 55-60 min, until a skewer comes out clean and the top springs back. Cool 10 min in tin, then on a rack. Crumb stays damp three days; kitchen smells of toffee and warm banana.

VARIATIONS: Brown butter + dark chocolate chunks. Spiced: cinnamon, nutmeg, toasted walnuts.

TIPS: Black-skinned bananas only; pale ones bake dry and bland. Don't overmix once flour is in, or the crumb turns tough. Rest batter 10 min before baking; flour hydrates, loaf rises evenly."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
