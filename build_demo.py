"""Write demo/data.js, the numbers behind demo/index.html."""
import json
from pathlib import Path

import analysis

# Nutrients offered in the demo, with the FDA Daily Value for adults where there is one
# (21 CFR 101.9). The names are the database's own.
NUTRIENTS = {
    "Energy (kcal)": ("Calories", "kcal", None),
    "Total lipid (fat)": ("Fat", "g", 78),
    "Fatty acids, total saturated": ("Saturated fat", "g", 20),
    "Cholesterol": ("Cholesterol", "mg", 300),
    "Sodium, Na": ("Sodium", "mg", 2300),
    "Carbohydrate, by difference": ("Carbohydrate", "g", 275),
    "Fiber, total dietary": ("Fiber", "g", 28),
    "Sugars, total": ("Sugars", "g", None),
    "Protein": ("Protein", "g", 50),
    "Calcium, Ca": ("Calcium", "mg", 1300),
    "Iron, Fe": ("Iron", "mg", 18),
    "Magnesium, Mg": ("Magnesium", "mg", 420),
    "Potassium, K": ("Potassium", "mg", 4700),
    "Zinc, Zn": ("Zinc", "mg", 11),
    "Selenium, Se": ("Selenium", "mcg", 55),
    "Vitamin A, RAE": ("Vitamin A", "mcg", 900),
    "Vitamin C, total ascorbic acid": ("Vitamin C", "mg", 90),
    "Vitamin D (D2 + D3)": ("Vitamin D", "mcg", 20),
    "Vitamin E (alpha-tocopherol)": ("Vitamin E", "mg", 15),
    "Vitamin B-6": ("Vitamin B6", "mg", 1.7),
    "Vitamin B-12": ("Vitamin B12", "mcg", 2.4),
    "Folate, DFE": ("Folate", "mcg", 400),
}


def main():
    table = analysis.wide_table(*analysis.load())
    groups = sorted(table["food_group"].unique())
    foods = []
    for row in table[["food", "food_group", *NUTRIENTS]].itertuples(index=False, name=None):
        values = [None if v != v else round(v, 3) for v in row[2:]]
        foods.append([row[0], groups.index(row[1]), *values])
    data = {"nutrients": list(NUTRIENTS.values()), "groups": groups, "foods": foods}
    out = Path(__file__).parent / "demo" / "data.js"
    out.write_text("const DATA = " + json.dumps(data, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"Wrote {len(foods):,} foods to {out}")


if __name__ == "__main__":
    main()
