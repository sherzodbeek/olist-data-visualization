# Olist E-Commerce: Data Visualization Project

**CSE 578: Data Visualization** · Master of Science in Software Engineering · American University of Technology · Fall 2026

- **Team:** Sherzod Omonov, Odiljon Mardanov, Ikromjon Inagamov
- **Instructor:** Dr. Shirin Noekhah

## About the project

[Olist](https://olist.com) is a Brazilian company that helps small shops sell on the big online marketplaces (Mercado Livre, Amazon, Americanas)
through one contract. It shared about 100,000 real, anonymized orders from 2016 to 2018 as the
[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) on Kaggle.

We model Olist as seven departments and use its data to answer one business question per chart.

| Department | Data available | Used in |
|---|---|---|
| Sales and Marketplace Operations | Yes | Step 2 (`customers.csv`), charts 3.1, 3.5, 3.6, 3.8, 3.9, 4.2 |
| Logistics and Fulfillment | Yes | Step 2 (`orders.csv`), charts 3.2, 3.3, 3.5, 3.7, 4.1, 4.2, 4.3 |
| Finance and Payments | Partial | chart 3.4 |
| Customer Experience | Yes | chart 3.7 |
| Marketing and Seller Acquisition | Separate dataset (Marketing Funnel), not used | – |
| Human Resources | No | – |
| Technology (IT and Engineering) | No | – |

## Project steps

| Step | Task | Where |
|---|---|---|
| 1 | Report: cover page, a 2-page introduction, 2 paragraphs per department, which departments have data | [`Olist_CSE578_Project_Report.docx`](Olist_CSE578_Project_Report.docx) |
| 2 | Two department CSV files (6 columns × 200 rows, 7 columns × 300 rows); read and print them; convert one to JSON and XML; read and print those | [`step2/`](step2/README.md) |
| 3 | Nine charts, each with its own scenario: histogram, density plot, box plot, violin plot, dot plot, strip plot, swarm plot, bar chart, bar chart with a log scale | [`step3/`](step3/README.md) |
| 4 | 13 data cleaning tasks with before and after screenshots; three charts: descriptive statistics, scatterplot matrix, heatmap | [`step4/`](step4/README.md) |

The notebooks contain the code; each chart notebook starts with a short header (the chart, its question and its department). The README of each step explains the code: for every chart the scenario, the features
(data type, scale, range and domain), why that chart was chosen, the library and the interpretation, and for every cleaning task the problem and the fix.

## The data

- The raw Kaggle files are in `data/olist/` (nine CSV files).
- **Step 2** picks **300 orders** with a fixed seed, so the same orders come out on every run.
- **Steps 3 and 4** use exactly these 300 orders. Extra columns for the same orders (price, freight, payments, reviews, products, sellers)
  are looked up in the Kaggle files by `order_id`. Nothing else is sampled or random, so every run draws the same charts.

If `data/olist/` is empty, download the dataset (needs a Kaggle account and API token):

```bash
kaggle datasets download -d olistbr/brazilian-ecommerce -p data/olist --unzip
```

## Setup

Tested with Python 3.14, pandas 3.1, Matplotlib 3.11 and seaborn 0.13.

```bash
python3 -m venv .venv
.venv/bin/pip install pandas matplotlib seaborn jupyterlab
```

## How to run

Run the steps in order, because each step uses the output of the one before:

```bash
.venv/bin/jupyter nbconvert --to notebook --execute --inplace step2/step2.ipynb
.venv/bin/jupyter nbconvert --to notebook --execute --inplace step3/0*.ipynb
.venv/bin/jupyter nbconvert --to notebook --execute --inplace step4/0*.ipynb
```

Or open the notebooks in JupyterLab (`.venv/bin/jupyter lab`) and run them one by one: in Step 3 and Step 4, the `00_` notebook first.

## Main findings

- **A typical order costs about R$ 108**, and bigger orders are paid in more installments (median R$ 66 when paid at once, R$ 217 with 7 to 12 installments).
- **Olist promises about 24 days but delivers in about 11**, so 92% of the orders arrive on time. The carrier's trip is 72% of the delivery time.
- **Distance decides almost everything.** Southeast sellers send 79% to 86% of every region's orders.
  Customers in the Southeast wait 8.9 days (median), in the North and Northeast almost 16, and shipping within one state is cheaper (R$ 12.01 vs R$ 18.30).
- **Late deliveries hurt reviews:** late orders get 2.26 stars on average, on-time orders 4.35.

## Repository layout

```
├── Olist_CSE578_Project_Report.docx   Step 1 report
├── data/olist/                        raw Kaggle CSV files
├── step2/
│   ├── step2.ipynb                    CSV, JSON and XML tasks
│   └── output/                        customers.csv, orders.csv, customers.json, customers.xml
├── step3/
│   ├── 00_data_preparation.ipynb      builds data/step3_dataset.csv (300 orders)
│   ├── 01_histogram.ipynb … 09_log_bar_chart.ipynb
│   ├── data/                          step3_dataset.csv
│   └── charts/                        the nine charts (PNG)
└── step4/
    ├── 00_data_cleaning.ipynb         13 cleaning tasks, builds data/step4_clean.csv
    ├── 01_descriptive_statistics.ipynb, 02_scatterplot_matrix.ipynb, 03_heatmap.ipynb
    ├── data/                          step4_clean.csv
    ├── charts/                        the three charts (PNG)
    └── screenshots/                   before and after output of every cleaning task
```
