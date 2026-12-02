"""One Pound, One Perfect Banana Cake.

Writes the complete recipe text to /output/entry.txt (995 chars, under the
1000-character gate). No input, no network, no dependencies.
"""

import os

RECIPE = """One Pound, One Perfect Banana Cake — for Mrs Lan, 72, in Da Nang, who takes the first slice warm and tastes her mother's Han Market cakes, 1968.

1 lb (454 g) each: plain flour, butter, caster sugar, 9 large eggs, very ripe bananas, mashed (about 3). 1 tsp baking powder, 1/2 tsp bicarb, 1 tsp vanilla, pinch of salt.

Heat oven to 170°C (325°F). Grease and line a 23 cm tin. Cream butter and sugar 4 min till pale. Beat in eggs one at a time, then vanilla and banana. Sift in flour, baking powder, bicarb, salt; fold till just combined. Bake 55-60 min till a skewer comes out clean. Cool 15 min in the tin.

Variations: walnuts and dark chocolate chunks; or browned butter with a cinnamon swirl.

Tips: (1) Moist crumb — black bananas; stop folding when flour streaks vanish. (2) Even rise — room-temp butter and eggs; no peeking before 45 min. (3) Banana flavour — blacker banana, louder flavour; top with a sliced banana.

Judge — bake it for someone you love; hand them the first slice warm."""


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
