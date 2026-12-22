# Step 4: Data cleaning and visualization

The data is the 300 orders prepared in Step 2. For these orders, the original records are taken from the Kaggle files (`data/olist/`): orders, customers, items, products, sellers, payments and reviews.
Nothing is sampled or random, so every run gives the same results.

## Files

| File | Contents |
|---|---|
| `00_data_cleaning.ipynb` | 13 data cleaning tasks, each with the data **before** and **after** the step; saves `data/step4_clean.csv` |
| `01_descriptive_statistics.ipynb` | Chart 1: Descriptive statistics for multiple variables, time of each delivery step |
| `02_scatterplot_matrix.ipynb` | Chart 2: Scatterplot matrix, what makes shipping expensive |
| `03_heatmap.ipynb` | Chart 3: Heatmap, from which region each region's orders come |
| `data/step4_clean.csv` | The clean dataset (300 orders × 29 columns, one row per order) |
| `charts/` | The three charts as PNG files |
| `screenshots/` | The output of every BEFORE and AFTER cell of the 13 cleaning tasks |

## How to run

1. Run `00_data_cleaning.ipynb` first. It needs `step2/output/orders.csv` (from Step 2) and the Kaggle CSV files in `data/olist/`.
2. Then run any chart notebook. Each one only reads `data/step4_clean.csv`.

```bash
cd step4
../.venv/bin/jupyter nbconvert --to notebook --execute --inplace 0*.ipynb
```

## The 13 cleaning tasks

| # | Task | Problem found in our data | Result |
|---|---|---|---|
| 1 | Rename columns | long names, spelling mistake `lenght` | short, correct names |
| 2 | Convert text to dates | dates stored as text | datetime columns |
| 3 | Restore leading zeros in ZIP codes | 76 customer and 83 seller codes lost their leading 0 | 5-character text codes |
| 4 | Standardize text | `d'oeste` and `d´oeste`: one city, two spellings | one spelling, title case |
| 5 | Translate category names | categories in Portuguese | English `category` column |
| 6 | Fill missing values | 5 products without a category | `unknown` |
| 7 | Drop columns with too many missing values | review comments 87% and 58% empty | columns removed |
| 8 | Remove duplicate records | 2 orders with two reviews | newest review kept (300 → 298 rows) |
| 9 | Fix impossible values | 2 orders picked up before the payment was approved | wrong approval time removed |
| 10 | Convert units | grams and centimeters | kilograms and liters |
| 11 | One row per order (items) | 334 item rows for 300 orders | 300 rows |
| 12 | One row per order (payments) | 327 payment rows for 300 orders | 300 rows |
| 13 | Detect outliers | very high freight costs | 30 real outliers flagged in `freight_outlier`, not deleted |

## The three charts

Each chart has a different scenario, different variables and visual channels, and a different color palette.

| # | Chart | Department | Variables | Visual channels | Palette | Answer |
|---|---|---|---|---|---|---|
| 1 | Descriptive statistics | Logistics | 5 durations in days | bar height, color hue (statistic) | `Set2` | Carrier transit is 72% of the delivery time; all steps are right-skewed |
| 2 | Scatterplot matrix | Logistics and Fulfillment, with Sales | price, freight, weight, volume, same state | x/y position, color hue (route) | `Dark2` | Freight rises with weight and size; same-state shipping is cheaper (R$ 12.01 vs 18.30) |
| 3 | Heatmap | Logistics and Fulfillment | seller region, customer region | color intensity, text | `YlOrRd` | Southeast sellers send 79% to 86% of every region's orders; the North has no sellers |
