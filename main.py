import os

ENTRY = """Cardamom Orange Donuts (12)
Dough: 420g bread flour, 180ml milk, 60g sugar, 7g instant yeast, 6g salt, 2g cardamom, 6g orange zest, 1 egg+1 yolk, 60g soft butter.
Glaze: 170g icing sugar, 35g butter, 35ml orange juice, 1g salt, 30g chopped pistachios.
1. Tangzhong: whisk 20g flour+100ml milk, cook stirring to 65°C paste; cool 10, warm.
2. Mix paste, other dough ingredients (milk 35°C) 2 min; rest 10 min.
3. Knead 5 min; butter 15g at a time, knead 5-7 min: smooth, just tacky, stretches thin. Cover, rise 60-75 min at 24°C, doubled.
4. Roll floured 1.2cm; cut 8cm rings/3cm holes on parchment. Rest scraps 10, reroll once. Cover, proof 30-40 min: puffy, dent springs back slowly.
5. Heat 5cm neutral oil to 175°C (thermometer); fry 3/batch on parchment (pull paper 20s), 60-75s/side, flip once, golden. Reheat 175°C/batch; drain on rack 3 min.
6. Brown glaze butter 2-3 min, nutty; cool 2. Whisk in rest except pistachios, thick ribbon. Dip warm tops, twist, lift; pistachios on, set 10 min.
"""


def main():
    # Gate: 1-1000 UTF-8 characters. The 20g/100ml tangzhong is part of
    # the 420g flour and 180ml milk, keeping the enriched dough rollable
    # while the crumb stays pillowy after the 175C fry.
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
