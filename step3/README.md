# Step 3: Visualization charts

Nine charts of the Olist project data, each answering a different business scenario.
Every chart has its own notebook with the scenario, the features (data type, scale, range and domain), why that chart was chosen, the library, the code and an interpretation.

## Files

| File | Contents |
|---|---|
| `00_data_preparation.ipynb` | Loads the 300 Step 2 orders, joins the matching Kaggle records, cleans and derives the features, data dictionary; saves `data/step3_dataset.csv` |
| `01_histogram.ipynb` | Chart 1: Histogram, order value |
| `02_density_plot.ipynb` | Chart 2: Density plot, actual vs promised delivery time |
| `03_box_plot.ipynb` | Chart 3: Box plot, delivery time by customer region |
| `04_violin_plot.ipynb` | Chart 4: Violin plot, distribution shape of the fulfillment stages |
| `05_dot_plot.ipynb` | Chart 5: Dot plot, typical vs average order value by state |
| `06_strip_plot.ipynb` | Chart 6: Strip plot, purchase time of day by weekday |
| `07_swarm_plot.ipynb` | Chart 7: Swarm plot, delivery delay vs promise by quarter |
| `08_bar_chart.ipynb` | Chart 8: Bar chart, monthly order volume |
| `09_log_bar_chart.ipynb` | Chart 9: Bar chart with a logarithmic scale, order status |
| `common.py` | Settings shared by all notebooks: file paths, colors, chart style and dataset loading |
| `data/step3_dataset.csv` | The prepared dataset (300 orders × 25 columns) |
| `charts/` | The nine charts as PNG files |

Charts 2, 3, 4, 5, 6 and 7 compare several groups or features within one chart. Nothing in the data preparation or the charts is random, so every run gives the same results.

## How to run

1. Run `00_data_preparation.ipynb` first. It needs `step2/output/` (from Step 2) and the Kaggle CSV files in `data/olist/`.
2. Then run any chart notebook. They only depend on `data/step3_dataset.csv`, not on each other.

To run everything from the command line:

```bash
cd step3
../.venv/bin/jupyter nbconvert --to notebook --execute --inplace 0*.ipynb
```

## Summary of findings

| # | Chart | Scenario | Key finding |
|---|---|---|---|
| 1 | Histogram | Value of an order | Right-skewed; median R$ 108, 79% of orders under R$ 200 |
| 2 | Density | Actual vs promised delivery | Delivered in ~11 days vs ~24 promised; 92% on time |
| 3 | Box plot | Delivery time by region | Northeast and North wait ~7 days longer than the Southeast |
| 4 | Violin | Fulfillment stage shape | Carrier transit (median 7.1 d) takes the most time; on a log scale, payment approval splits into minutes (71%) and days (29%) |
| 5 | Dot plot | Spending by state | MG customers spend the most per order among large markets; means in RS and PE are inflated by a few large orders |
| 6 | Strip plot | Purchase time by weekday | 77% of orders between 10:00 and 22:00; none 02:00 to 05:00 |
| 7 | Swarm plot | Delivery reliability over time | 18% late in 2018 Q1, at most 10% in other quarters |
| 8 | Bar chart | Monthly order volume | 2.4x growth (H1 2018 vs H1 2017); Black Friday spike |
| 9 | Log bar chart | Order status exceptions | 98.3% delivered; the log scale reveals the 1-in-60 exceptions |

**Main thread across the charts:** delivery speed depends on geography (3) and on the carrier stage (4). Reliability collapsed after the Black Friday volume peak (7, 8), even though Olist's promises are very conservative overall (2).
