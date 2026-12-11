import os

ENTRY = """Cardamom Orange Donuts (12)
Dough: 420g bread flour, 180ml milk, 60g sugar, 7g instant yeast, 6g salt, 2g cardamom, 6g orange zest, 68g egg+yolk, 60g soft butter.
Glaze: 170g icing sugar, 35g butter, 35ml orange juice, 1g salt, 30g chopped pistachios.
1. Tangzhong: whisk 20g flour+100ml milk, cook stirring to 65°C paste; cool 10 min.
2. Mix paste, rest of flour/milk (35°C), sugar, yeast, salt, cardamom, zest, eggs 2 min; rest 10 min.
3. Knead 5 min; add butter 15g at a time, knead 5-7 min, smooth, elastic, just tacky. Rise 60-75 min at 24°C, doubled.
4. Roll floured 1.2cm thick; cut 8cm rings (3cm holes) on parchment. Rest scraps 10 min, reroll once. Proof 30-40 min, puffy, dent springs back.
5. Heat 5cm oil to 175°C; fry 3/batch on parchment (pull paper 20s), 60-75s/side, flip once, golden. Reheat to 175°C each batch; drain 3 min.
6. Brown glaze butter 2-3 min, nutty; cool 2 min. Whisk in rest of glaze except pistachios, thick. Dip warm tops, twist, lift; add pistachios, set 10 min.
"""


def main():
    # Gate: 1-1000 UTF-8 characters. Flour 420g total with a 20g/100ml
    # tangzhong holding part of the 180ml milk, so the enriched dough
    # stays rollable yet fries up pillowy and moist.
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
