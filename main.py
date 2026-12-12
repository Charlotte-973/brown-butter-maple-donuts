import os

# Brown-Butter Maple Donuts: the recipe text below is the entry; main() writes it verbatim.
TEXT = """Brown-Butter Maple Donuts (12 rings)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 5g fine salt, 1 tsp cardamom, 240ml milk at 40°C, 2 eggs (100g), 60g browned butter (melt till amber, cool), 1 tsp vanilla; oil to fry.
Glaze: 200g icing sugar, 60ml maple syrup, 30ml milk, pinch salt; flaky salt.
1. Whisk dry ingredients. Add milk, eggs, vanilla; mix 2 min. Knead in brown butter 8-10 min until smooth, elastic, slightly tacky (flour 1 tbsp at a time if sticky).
2. Cover, rise 60-75 min at ~24°C until doubled.
3. Roll 1.5cm thick on floured board. Cut 8cm rounds, 3cm holes; rest scraps 10 min, reroll once. On floured parchment, cover, proof 30-40 min until puffy; a fingertip dent springs back slowly.
4. Heat 5cm oil to 175-180°C. Fry 3-4 at a time, 60-75 sec per side, to deep golden; hold that range. Drain on rack 2 min.
5. Whisk glaze thick but pourable. Dip warm tops, let excess drip, add flaky salt. Set 10 min; best within 4 hours. Nutty, pillowy, salty-sweet."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
