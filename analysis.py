"""Load and query the USDA food database (database.json).

Every amount in the database is per 100 g of food.
"""
import json
from pathlib import Path

import pandas as pd

DATA = Path(__file__).with_name("database.json")


def load(path=DATA):
    """Return (foods, nutrients): one row per food, and one per food and nutrient."""
    with open(path, encoding="utf-8") as f:
        records = json.load(f)

    foods = pd.DataFrame(
        [(r["id"], r["description"], r["group"], r["manufacturer"] or None) for r in records],
        columns=["id", "food", "food_group", "manufacturer"],
    )
    nutrients = pd.DataFrame(
        [(r["id"], n["description"], n["group"], n["units"], n["value"])
         for r in records for n in r["nutrients"]],
        columns=["id", "nutrient", "nutrient_group", "unit", "value"],
    )
    # The source repeats some nutrient rows exactly; keep one of each.
    nutrients = nutrients.drop_duplicates(ignore_index=True)

    # "Energy" is listed twice per food, in kcal and in kJ. Give each its own
    # name so that no average ever mixes the two units.
    energy = nutrients["nutrient"] == "Energy"
    nutrients.loc[energy, "nutrient"] = "Energy (" + nutrients.loc[energy, "unit"] + ")"
    return foods, nutrients


def wide_table(foods, nutrients):
    """One row per food, one column per nutrient. Unmeasured nutrients are NaN."""
    values = nutrients.pivot(index="id", columns="nutrient", values="value")
    return foods.set_index("id").join(values)


def median_by_group(table, nutrient):
    """Median amount of a nutrient per 100 g in each food group, highest first."""
    return table.groupby("food_group")[nutrient].median().dropna().sort_values(ascending=False)


def top_foods(table, nutrient, n=10):
    """The n foods with the most of a nutrient per 100 g."""
    return table.nlargest(n, nutrient)[["food", "food_group", nutrient]]


def per_100_kcal(table, nutrient, min_kcal=5):
    """Amount of a nutrient per 100 kcal.

    Foods under min_kcal per 100 g (water, tea, salt) are NaN, because dividing
    by almost nothing gives a huge, meaningless number.
    """
    kcal = table["Energy (kcal)"]
    return table[nutrient] / kcal.where(kcal >= min_kcal) * 100
