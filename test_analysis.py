import json

import pytest

import analysis


@pytest.fixture
def table(tmp_path):
    def food(id, name, group, kcal, zinc):
        nutrients = [{"value": kcal, "units": "kcal", "description": "Energy", "group": "Energy"},
                     {"value": kcal * 4.184, "units": "kJ", "description": "Energy", "group": "Energy"}]
        if zinc is not None:
            # Listed twice on purpose: the real file repeats rows too.
            nutrients += [{"value": zinc, "units": "mg", "description": "Zinc", "group": "Elements"}] * 2
        return {"id": id, "description": name, "group": group, "manufacturer": "", "nutrients": nutrients}

    path = tmp_path / "db.json"
    path.write_text(json.dumps([
        food(1, "Oyster", "Fish", 50, 40), food(2, "Cod", "Fish", 100, 1),
        food(3, "Steak", "Beef", 200, 6), food(4, "Tea", "Drinks", 1, 0.5),
        food(5, "Mystery", "Beef", 100, None)]))
    foods, nutrients = analysis.load(path)
    assert len(nutrients) == 5 * 2 + 4  # repeated zinc rows were dropped
    return analysis.wide_table(foods, nutrients)


def test_energy_units_are_kept_apart(table):
    assert table.loc[1, "Energy (kcal)"] == 50
    assert table.loc[1, "Energy (kJ)"] == pytest.approx(209.2)


def test_median_by_group_ignores_missing_values(table):
    assert analysis.median_by_group(table, "Zinc").to_dict() == {"Fish": 20.5, "Beef": 6, "Drinks": 0.5}


def test_top_foods(table):
    assert analysis.top_foods(table, "Zinc", 2)["food"].tolist() == ["Oyster", "Steak"]


def test_per_100_kcal_skips_foods_with_almost_no_calories(table):
    result = analysis.per_100_kcal(table, "Zinc")
    assert result[1] == 80
    assert result.isna()[4]
