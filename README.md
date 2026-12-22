# USDA food analysis

Which foods carry which nutrients? This project explores 6,636 foods from the USDA database, by weight and by calories.

**What it finds**

- Beef has the most zinc of any food group, whether you compare by weight or by calories.
- Oysters are the richest single food in zinc, with up to 91 mg per 100 g.
- Comparing by calories lifts vegetables from 21st to 8th place for zinc and drops nuts and seeds from 3rd to 13th.

## Try the demo

Open `demo/index.html` in a browser. Pick a nutrient, compare by grams or calories, and click any food to see its nutrition label.

## Run the analysis

```
pip install -r requirements.txt
jupyter notebook usda_db_da.ipynb
```

| File | What it is |
|---|---|
| `usda_db_da.ipynb` | The analysis, with explanations and charts |
| `analysis.py` | Loading, cleaning and ranking functions |
| `build_demo.py` | Rebuilds `demo/data.js` from the database |
| `test_analysis.py` | Tests, run with `pytest` |
| `database.json` | The data: an older USDA release, with amounts per 100 g |

For current values, see [FoodData Central](https://fdc.nal.usda.gov/).
