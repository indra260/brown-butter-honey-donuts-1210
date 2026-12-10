import os

ENTRY = """Brown-Butter Honey Glazed Donuts (12)
Dough: 400g all-purpose flour, 50g sugar, 7g active dry yeast, 6g salt, 1/4 tsp nutmeg, 180ml whole milk at 40°C, 1 large egg (50g), 45g soft butter, 1L neutral oil.
Glaze: 200g icing sugar, 30g butter, 20g honey, 45ml milk, 5ml vanilla, 1g salt.
1. Whisk milk, yeast and 1 tsp sugar; rest 5 min until foamy. Add flour, remaining sugar, salt, nutmeg and egg; mix to a shaggy dough.
2. Knead 6-8 min, adding butter gradually, until smooth, elastic and tacky, not sticky. Cover; rise 60-90 min until doubled.
3. Roll on floured surface to 1.2cm thick. Cut 8cm rings with 3cm holes; reroll scraps once after 10 min rest. Cover; proof 30-45 min until puffy.
4. Heat 5cm oil to 175°C. Fry 3 at a time, 60-75 sec per side, until deep golden; let oil return to 175°C between batches. Drain on rack 2 min.
5. Brown glaze butter 2-3 min until nutty. Whisk in honey, milk, vanilla, salt, then icing sugar until pourable. Dip warm tops; set 10 min. Eat same day.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
