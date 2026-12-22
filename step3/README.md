# Step 3: Visualization charts

Nine charts of the Olist project data. Each chart answers a different business question for one department.
Every chart has its own notebook with the scenario, the features (data type, scale, range and domain), why that chart was chosen, the library, the code and an interpretation.

The data is the 300 orders prepared in Step 2, with extra columns for the same orders taken from the original Kaggle files.
Nothing is sampled or random, so every run gives the same results.

## Files

| File | Contents |
|---|---|
| `00_data_preparation.ipynb` | Loads the 300 Step 2 orders, adds the matching Kaggle records, creates the features and saves `data/step3_dataset.csv` |
| `01_histogram.ipynb` | Chart 1: Histogram, how much customers spend per order |
| `02_density_plot.ipynb` | Chart 2: Density plot, actual vs promised delivery time |
| `03_box_plot.ipynb` | Chart 3: Box plot, delivery time by customer region |
| `04_violin_plot.ipynb` | Chart 4: Violin plot, order value by number of installments |
| `05_dot_plot.ipynb` | Chart 5: Dot plot, average shipping cost by state |
| `06_strip_plot.ipynb` | Chart 6: Strip plot, purchase time by weekday |
| `07_swarm_plot.ipynb` | Chart 7: Swarm plot, delivery delay vs review score |
| `08_bar_chart.ipynb` | Chart 8: Bar chart, orders per month |
| `09_log_bar_chart.ipynb` | Chart 9: Bar chart with a logarithmic scale, orders per state |
| `data/step3_dataset.csv` | The prepared dataset (300 orders × 15 columns) |
| `charts/` | The nine charts as PNG files |

Charts 2, 3, 4, 6 and 7 compare several groups or features in one chart.

## How to run

1. Run `00_data_preparation.ipynb` first. It needs `step2/output/` (from Step 2) and the Kaggle CSV files in `data/olist/`.
2. Then run any chart notebook. Each one only reads `data/step3_dataset.csv`.

To run everything from the command line:

```bash
cd step3
../.venv/bin/jupyter nbconvert --to notebook --execute --inplace 0*.ipynb
```

## Summary of findings

| # | Chart | Department | Question | Answer |
|---|---|---|---|---|
| 1 | Histogram | Sales | How much do customers spend per order? | Typical order R$ 108; 189 of 300 orders cost R$ 50 to 200 |
| 2 | Density | Logistics | Does Olist deliver faster than it promises? | Delivered in about 11 days, promised about 24; 92% on time |
| 3 | Box plot | Logistics | Which regions wait longest? | Southeast 8.9 days (median), Northeast and North almost 16 |
| 4 | Violin | Finance | Are bigger orders paid in more installments? | Median R$ 66 when paid at once, R$ 217 with 7 to 12 installments |
| 5 | Dot plot | Logistics | Where is shipping most expensive? | São Paulo R$ 16.29 per order, Ceará R$ 31.36 |
| 6 | Strip plot | Sales and Marketplace Operations | When do customers order? | 08:00 to midnight; busiest on Tuesday and Wednesday |
| 7 | Swarm plot | Customer Experience | Do late deliveries get low scores? | Late orders average 2.26 stars, on-time orders 4.35 |
| 8 | Bar chart | Sales | How did orders change over time? | About 11 orders per month in 2017, about 20 in 2018; Black Friday peak |
| 9 | Log bar chart | Sales | Where do customers live? | São Paulo 41% of orders; 7 states have only 1 or 2 |

**Main story:** most customers live near São Paulo, where delivery is fast and cheap (charts 3, 5, 9).
Customers far away wait longer and pay more for shipping, and when an order arrives late the review score drops sharply (chart 7).
