import os

ENTRY = """Maple Pecan Donuts (12)
Dough: 420g bread flour, 55g sugar, 7g instant yeast, 6g salt, 180ml milk, 35°C, egg+yolk (68g), 60g soft butter, 1L neutral oil.
Glaze: 180g icing sugar, 40g butter, 35g maple syrup, 35ml milk, 5ml vanilla, 2g salt, 40g chopped toasted pecans.
1. Mix flour, sugar, yeast, salt, milk, eggs 2 min; rest 10 min.
2. Knead 5 min; knead in butter 15g at a time, then 5-7 min until smooth, elastic, just tacky. Cover; rise 60-75 min at 24°C until doubled.
3. Roll 1.2cm thick, cut 8cm rings (3cm holes) on parchment squares. Rest scraps 10 min, reroll once. Cover, proof 30-40 min until puffy; a fingertip dent springs back slowly.
4. Heat 5cm oil to 175°C; fry 3 at a time on parchment (pull paper at 20s), 60-75s/side, flipping once, until deep golden. Reheat to 175°C between batches; drain 3 min.
5. Brown butter 2-3 min until nutty, cool 2 min; whisk in maple, milk, vanilla, salt, then icing sugar: thick, pourable. Dip warm tops, twist, lift; add pecans now. Set 10 min.
"""


def main():
    # Gate: 1-1000 UTF-8 characters. Ratios: 420g flour, 248g milk+egg,
    # 55g sugar, 60g butter, 7g yeast, 6g salt -- enriched, rollable, light.
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
