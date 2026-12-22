# Step 4: Data cleaning and visualization

The data is the 300 orders prepared in Step 2. For these orders, the original records are taken from the Kaggle files (`data/olist/`): orders, customers, items, products, sellers, payments and reviews.
Nothing is sampled or random, so every run gives the same results.

The notebooks contain the code. This README explains every cleaning task (problem, why fix it, fix) and describes every chart: the scenario, the features, why that chart was chosen, the library and the interpretation.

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

## Part 1: Data cleaning

We clean the data of the **300 orders prepared in Step 2**.
Step 2 kept only a few columns, so here we go back to the original Kaggle files (`data/olist/`) and take every record that belongs to these 300 orders:
their orders, customers, order items, products, sellers, payments and reviews.
These raw tables contain real data-quality problems. We fix them in **13 cleaning tasks**.

Every task has two code cells in the notebook, marked `# Task N - BEFORE` and `# Task N - AFTER`: **BEFORE** shows the data with the problem, **AFTER** fixes it and shows the same data again.
Screenshots of both outputs are in `screenshots/`.

At the end, the clean tables are joined into one dataset with **one row per order**, `data/step4_clean.csv`, which the three charts use.

| # | Task | Table | Problem found in our data | Result |
|---|---|---|---|---|
| 1 | Rename columns | orders, products | long names, spelling mistake `lenght` | short, correct names |
| 2 | Convert text to dates | orders, reviews | dates stored as text | datetime columns |
| 3 | Restore leading zeros in ZIP codes | customers, sellers | 76 customer and 83 seller codes lost their leading 0 | 5-character text codes |
| 4 | Standardize text | customers, sellers | `d'oeste` and `d´oeste`: one city, two spellings | one spelling, title case |
| 5 | Translate category names | products | categories in Portuguese | English `category` column |
| 6 | Fill missing values | products | 5 products without a category | `unknown` |
| 7 | Drop columns with too many missing values | reviews | review comments 87% and 58% empty | columns removed |
| 8 | Remove duplicate records | reviews | 2 orders with two reviews | newest review kept (300 → 298 rows) |
| 9 | Fix impossible values | orders | 2 orders picked up before the payment was approved | wrong approval time removed |
| 10 | Convert units | products | grams and centimeters | kilograms and liters |
| 11 | One row per order (items) | items | 334 item rows for 300 orders | 300 rows |
| 12 | One row per order (payments) | payments | 327 payment rows for 300 orders | 300 rows |
| 13 | Detect outliers | items | very high freight costs | 30 real outliers flagged in `freight_outlier`, not deleted |

### Load the raw data

`load()` reads one Kaggle file and keeps only the rows that belong to our 300 orders.

### Task 1: Rename columns

**Problem:** the column names of the orders table are very long (`order_delivered_customer_date`),
and two product columns are misspelled: `product_name_lenght` and `product_description_lenght`.

**Why fix it:** short, correct names make every later line of code shorter and easier to read,
and nobody has to remember a spelling mistake.

**Fix:** rename the columns with `rename()`.

Screenshots: [before](screenshots/task01_before.png) · [after](screenshots/task01_after.png)

### Task 2: Convert text to dates

**Problem:** the dates are stored as text (data type `str`).

**Why fix it:** we cannot calculate with text. To know how many days a delivery took,
or which of two dates came first, the columns must have a date data type.

**Fix:** convert the date columns to the datetime type with `pd.to_datetime()`.

Screenshots: [before](screenshots/task02_before.png) · [after](screenshots/task02_after.png)

### Task 3: Restore leading zeros in ZIP codes

**Problem:** a Brazilian ZIP code prefix always has 5 digits, for example `05445` in São Paulo.
pandas read the column as a number, so the leading zero was lost: `05445` became `5445`.

**Why fix it:** a ZIP code is a code, not an amount (we never add up ZIP codes).
As a number it has the wrong length and would not match the same code written correctly in another file.

**Fix:** convert the codes to text and add the missing zeros on the left with `str.zfill(5)`.

Screenshots: [before](screenshots/task03_before.png) · [after](screenshots/task03_after.png)

### Task 4: Standardize text

**Problem:** the city *Santa Bárbara d'Oeste* is written in two ways in the sellers table:
with an apostrophe `'` and with an accent sign `´`. All city names are also in lower case.

**Why fix it:** a computer treats two spellings as two different cities, so any count per city would be wrong.
Title case (`Sao Paulo`) is also easier to read in tables and charts.

**Fix:** replace `´` with `'`, and write every city name in title case with `str.title()`.

Screenshots: [before](screenshots/task04_before.png) · [after](screenshots/task04_after.png)

### Task 5: Translate category names

**Problem:** the product categories are in Portuguese, for example `cama_mesa_banho`.

**Why fix it:** most readers of our charts and report do not speak Portuguese.

**Fix:** Olist provides a translation table (Portuguese name → English name). We use it to add an English `category` column.

Screenshots: [before](screenshots/task05_before.png) · [after](screenshots/task05_after.png)

### Task 6: Fill missing values

**Problem:** 5 products have no category (and no name length, description length and number of photos).

**Why fix it:** products without a category would disappear from every count or chart grouped by category.

**Fix:** we cannot guess the real category, so we fill in the word `unknown`.
The other three empty columns are not used in this project, so they stay as they are.

**Note:** the orders table also has empty dates: 5 orders have no delivery date (2 canceled, 2 shipped, 1 invoiced).
These are **not errors**: the orders were never delivered, so there is no date to fill in.
We keep them empty, and the delivery charts use only the delivered orders.

Screenshots: [before](screenshots/task06_before.png) · [after](screenshots/task06_after.png)

### Task 7: Drop columns with too many missing values

**Problem:** most customers give only a star score and write no comment:
the comment title is missing in 87% of the reviews and the comment message in 58%.

**Why fix it:** a column that is mostly empty carries little information. The comments are also free text in Portuguese,
which this project does not analyze (we use the star score).

**Fix:** drop the two comment columns with `drop()`.

Screenshots: [before](screenshots/task07_before.png) · [after](screenshots/task07_after.png)

### Task 8: Remove duplicate records

**Problem:** 2 orders have two reviews each.

**Why fix it:** these orders would be counted twice in every review statistic, for example the average score.

**Fix:** keep only the newest review of each order (the customer's final opinion) with `drop_duplicates()`.

Screenshots: [before](screenshots/task08_before.png) · [after](screenshots/task08_after.png)

### Task 9: Fix impossible values

**Problem:** the steps of an order must happen in this order: purchase → payment approved → picked up by the carrier → delivered.
In 2 orders the carrier picked the parcel up *before* the payment was approved, which is impossible.
In the first one the "approval" is even 5 days after the customer received the parcel, so the approval time is the wrong value.

**Why fix it:** impossible times give impossible durations, for example −9 days of seller handling, which would distort every average.

**Fix:** we cannot know the real approval time, so we delete it (set it to missing: `NaT`, "not a time").
The other dates of these orders are fine and stay.

Screenshots: [before](screenshots/task09_before.png) · [after](screenshots/task09_after.png)

### Task 10: Convert units

**Problem:** the product weight is in grams (up to 30,000 g), and the size is given as three lengths in centimeters.

**Why fix it:** kilograms and liters are easier to read and compare, and one volume number is simpler than three lengths.

**Fix:** weight in kg = grams / 1,000; volume in liters = length × height × width / 1,000 (1 liter = 1,000 cm³).

Screenshots: [before](screenshots/task10_before.png) · [after](screenshots/task10_after.png)

### Task 11: Combine rows: one row per order (items)

**Problem:** the items table has one row per item, so an order with 3 items has 3 rows (27 orders have more than one row).
Two identical rows are *not* duplicates here: they mean the customer bought 2 units of the same product.

**Why fix it:** when the items are joined to the orders, an order with several rows would be counted several times.

**Fix:** first add the product and seller details to every item. Then combine the rows of each order into one with `groupby().agg()`:
add up the prices, freight costs, weights and volumes, count the items, and keep the category and seller state of the first item.

Screenshots: [before](screenshots/task11_before.png) · [after](screenshots/task11_after.png)

### Task 12: Combine rows: one row per order (payments)

**Problem:** an order can be paid in several parts, for example with a credit card and some vouchers.
Each part is a separate row, so 15 orders have several payment rows.

**Why fix it:** as in Task 11, we need one row per order to join the tables without counting an order twice.

**Fix:** combine the rows of each order with `groupby().agg()`: the total amount paid, the largest number of installments,
and as payment type the method that paid the largest part.

Screenshots: [before](screenshots/task12_before.png) · [after](screenshots/task12_after.png)

### Task 13: Detect outliers

**Problem:** a few orders have a much higher freight (shipping) cost than the others.

**Why fix it:** an outlier can be a typing error, which must be corrected, or a real value, which must be kept.
We have to check which one it is before we use the data.

**Fix:** find the outliers with the **IQR rule**: a value above Q3 + 1.5 × IQR is an outlier (IQR = Q3 − Q1, the range of the middle half of the values).
Then compare their weight and size with the normal orders.

**Decision:** the outliers are real orders, not errors. Their products are much heavier and bigger than normal
(median weight 5.7 kg and volume 40 liters, against 0.6 kg and 5.7 liters for the other orders), and heavy parcels cost more to ship. Deleting them would hide real shipping costs,
so we **keep them** and mark them in the new column `freight_outlier`, so that an analysis can include or exclude them.

Screenshots: [before](screenshots/task13_before.png) · [after](screenshots/task13_after.png)

### Build the clean dataset

Now every table has one row per order (or per customer), so we can join them without counting an order twice.
We also add:
- the **region** of the customer and of the seller (Brazil's five regions);
- the **duration of each step** of an order, in days.

### Save the clean dataset

**Reading the file later:** use `pd.read_csv("data/step4_clean.csv", dtype={"customer_zip_code_prefix": str})`,
otherwise pandas turns the ZIP codes into numbers again and the leading zeros of Task 3 are lost.

#### Missing values in the clean dataset
All missing values are explained: 5 orders were not delivered (no delivery date), 2 approval times were impossible (Task 9),
and 2 delivered orders have no review.

## Part 2: The three charts

Each chart has a different scenario, different variables and visual channels, and a different color palette.

| # | Chart | Department | Variables | Visual channels | Palette | Answer |
|---|---|---|---|---|---|---|
| 1 | Descriptive statistics | Logistics | 5 durations in days | bar height, color hue (statistic) | `Set2` | Carrier transit is 72% of the delivery time; all steps are right-skewed |
| 2 | Scatterplot matrix | Logistics and Fulfillment, with Sales | price, freight, weight, volume, same state | x/y position, color hue (route) | `Dark2` | Freight rises with weight and size; same-state shipping is cheaper (R$ 12.01 vs 18.30) |
| 3 | Heatmap | Logistics and Fulfillment | seller region, customer region | color intensity, text | `YlOrRd` | Southeast sellers send 79% to 86% of every region's orders; the North has no sellers |

Every chart notebook starts with `plt.style.use("default")` and `sns.set_theme(style="whitegrid")`: the first stops a dark editor theme from changing the chart colors, the second gives a white background with light grid lines.

### Chart 1 – Descriptive statistics for multiple variables: how long does each step of a delivery take?

Notebook: [`01_descriptive_statistics.ipynb`](01_descriptive_statistics.ipynb)

**Department:** Logistics and Fulfillment

#### Scenario
After a purchase, an order goes through three steps: the **payment is approved**, the **seller prepares the parcel** and hands it to the carrier,
and the **carrier delivers** it. The logistics team wants to know which step takes the most time, how much the times vary from order to order,
and how the total compares with the delivery time promised to the customer.

#### Features
Only the 295 delivered orders are used. All five variables are measured in days, so they can be compared on one axis.

| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `approval_days` | float | ratio | 0.00 to 3.83 days | 0 days or more (purchase → payment approved) |
| `handling_days` | float | ratio | 0.04 to 35.55 days | 0 days or more (payment approved → handed to the carrier) |
| `transit_days` | float | ratio | 0.68 to 66.05 days | 0 days or more (handed to the carrier → delivered) |
| `delivery_days` | float | ratio | 1.15 to 68.84 days | 0 days or more (purchase → delivered) |
| `promised_days` | float | ratio | 4.48 to 55.34 days | 0 days or more (purchase → promised delivery date) |

`approval_days` and `handling_days` have 293 values: the 2 impossible approval times were removed in cleaning Task 9.

#### Why this chart?
- **The question:** which step of a delivery takes the most time, and how much do the times vary from order to order?
- **The data:** five numeric variables (float, ratio scale), all measured in the **same unit, days**.
- **Why descriptive statistics:** 295 orders are too many values to compare one by one. Three numbers summarize each variable:
  the **mean** (the average), the **median** (the middle value: half of the orders are faster, half are slower)
  and the **standard deviation** (how far the values typically are from the mean).
  If the mean is much higher than the median, a few very slow orders pull the average up.
- **Why a grouped bar chart:** it shows the three statistics of all five variables side by side on **one** axis.
  We can compare the steps with each other (which bars are highest) and the mean with the median of each step.
  One shared axis is correct here because all five variables are in days.
- **Why not another chart:** a table gives the same numbers but is slower to compare by eye;
  a box plot shows the median and the quartiles, but not the mean and the standard deviation.

#### Visual channels
- **x position:** the variable (step of the order)
- **bar height:** the value of the statistic, in days
- **color hue:** the statistic (mean, median or standard deviation)

#### Color palette
`Set2`: a soft qualitative palette. The three colors are easy to tell apart, and none looks more important than the others,
which fits three statistics of equal importance.

#### Scale
A linear y-axis that starts at 0 days, so the height of a bar is proportional to the number of days.
All values are between 0 and 25 days, so a log scale is not needed.

#### Library
pandas (`agg` for the statistics, `plot.bar` for the chart, built on Matplotlib); the palette comes from Seaborn.

#### The chart

![Chart 1 – Descriptive statistics for multiple variables](charts/01_descriptive_statistics_delivery_steps.png)

#### Interpretation

**Question:** how long does each step of a delivery take?

**Answer:** **carrier transit takes the most time**: 9.1 days on average, about 72% of the average total of 12.7 days.
Seller handling takes 3.2 days, and payment approval almost no time (median 21 minutes).
All steps are right-skewed (mean higher than median), so the median describes a typical order better than the mean.

**What the chart shows:**
- **Carrier transit** is the highest group of bars: mean 9.1 days, median 7.1 days.
- **Seller handling** takes 3.2 days on average (median 1.8 days).
- **Payment approval** is almost zero: the median is 21 minutes (0.01 days, shown as 0.0).
  Only 44 payments (15%) needed more than 1 day (at most 3.8 days), and 35 of them were bank slips (*boleto*),
  which are approved only after the customer pays the slip at a bank.
- **The mean bar is higher than the median bar in all four real steps.** Most orders are fast, but a few very slow orders pull the mean up
  (skewness 2.1 to 3.8; a symmetric variable has a skewness near 0).
- **The times vary a lot:** the standard deviation of transit (8.1 days) is almost as large as its mean (9.1 days), so it is hard to predict when a parcel arrives.
- The means of the three steps add up to the mean total (0.4 + 3.2 + 9.1 ≈ 12.7 days). Medians do not add up like this (0.0 + 1.8 + 7.1 = 8.9, not 10.8).
- **The promised time behaves differently:** its mean (24.4) and median (24.2) are almost equal and the skewness is low (0.67),
  so Olist sets its promises in a regular way, and the promise is more than twice the real median delivery time.

**For the business:** to deliver faster, the biggest gain is in carrier transit (faster carriers or shorter routes, see Chart 3);
shorter handling deadlines for sellers would save one or two more days.

### Chart 2 – Scatterplot matrix: what makes shipping expensive?

Notebook: [`02_scatterplot_matrix.ipynb`](02_scatterplot_matrix.ipynb)

**Department:** Logistics and Fulfillment (freight cost), with Sales and Marketplace Operations

#### Scenario
Customers pay a freight (shipping) cost on top of the product price, and a high freight cost can stop them from buying.
The logistics team wants to know **what the freight cost depends on**: the weight of the products, their size, their price,
or the distance, that is, whether the seller is in the same state as the customer.

#### Features
| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `price` | float | ratio | R$ 6.99 to R$ 1,534.90 | above R$ 0 (sum of the item prices of the order) |
| `freight_value` | float | ratio | R$ 7.39 to R$ 145.99 | R$ 0 or more (0 = free shipping) |
| `weight_kg` | float | ratio | 0.05 to 34.20 kg | above 0 kg (converted from grams in cleaning Task 10) |
| `volume_liters` | float | ratio | 0.35 to 210.00 liters | above 0 liters (from length × height × width, Task 10) |
| `Seller and customer` (new) | categorical | nominal | 2 values | "In the same state" or "In different states" |

The new column compares `seller_state` and `customer_state`.
One order had free shipping (R$ 0). A log scale cannot show 0, so the chart uses the other **299 orders**.

#### Why this chart?
- **The question:** what does the freight cost depend on: weight, size, price or distance?
- **The data:** four numeric variables (float, ratio scale) and one categorical variable with two values (same state / different states).
- **Why a scatterplot matrix:** to find what the freight depends on, we must look at the relationship between **every pair** of variables.
  A scatterplot matrix draws all pairs at once in a 4 × 4 grid. Each panel is a scatter plot of two variables:
  a cloud going up to the right means "when one is larger, the other is larger too".
  The diagonal shows the distribution of each variable.
- **Why color:** coloring the points by "same state / different states" adds the distance to every panel,
  so we can see whether the same kind of product costs more to ship over a longer distance.
- **Why not another chart:** one scatter plot shows only one pair, so we would need six separate charts;
  a correlation table gives one number per pair but hides the shape of the clouds and the difference between the two groups.

#### Visual channels
- **x and y position:** two of the four numeric variables in each panel
- **color hue:** seller and customer in the same state or in different states
- **diagonal:** the shape of the distribution (density curve) of each variable, per group

#### Color palette
`Dark2`: two strong colors, green and orange, that differ in both color and brightness,
so the two groups stay easy to tell apart even where the points overlap.

#### Scale
All axes are **logarithmic**. The values are very spread out: the weight goes from 0.05 kg to 34 kg and the price from R$ 7 to R$ 1,535.
On a linear scale almost all points would be squeezed into the bottom-left corner of each panel.
On a log scale every step multiplies the value (1 → 10 → 100), so the points spread out and the relationships become visible.

#### Library
Seaborn (`PairGrid`: one grid of panels, filled with `scatterplot` and `kdeplot`), built on Matplotlib.

#### The chart

![Chart 2 – Scatterplot matrix](charts/02_scatterplot_matrix_shipping_cost.png)

#### Interpretation

**Question:** what makes shipping expensive?

**Answer:** **the weight and size of the parcel, and the distance.** Orders of 10 kg or more cost about four times as much to ship
as orders under 1 kg, and the same kind of products cost less to ship within one state (median R$ 12.01) than between states (R$ 18.30).

**What the chart shows:**
- **Weight and volume rise together most strongly** (Spearman correlation 0.78): in the Weight–Volume panels the points form a narrow band going up to the right.
  Heavy products are also big.
- **Freight rises with weight (0.46) and volume (0.40).** In the freight row the clouds go up to the right:
  orders under 1 kg cost R$ 15.11 to ship (median), orders of 10 kg or more R$ 63.14.
- **Price is related to everything only moderately (0.44 to 0.51):** expensive products tend to be heavier,
  but there are many cheap heavy products and expensive light ones, so the clouds with price are wide.
- **Distance matters:** in every freight panel the green points (same state) lie *below* the orange ones (different states).
  The median freight is R$ 12.01 within one state and R$ 18.30 between states, although the products weigh about the same
  (median 0.70 kg and 0.65 kg). The freight curve on the diagonal shows the same: green peaks near R$ 12, orange near R$ 17.
- On the weight and volume diagonals the green and orange curves almost cover each other, so both groups buy similar products;
  the difference in freight comes from the distance, not from the products.
- Almost all same-state orders are in the Southeast (mostly São Paulo); in the other regions almost no order comes from a seller in the same state (see Chart 3).

**For the business:** sellers closer to the customers would make shipping cheaper,
and the freight of heavy products is a good target for shipping promotions.

### Chart 3 – Heatmap: where do the customers' parcels come from?

Notebook: [`03_heatmap.ipynb`](03_heatmap.ipynb)

**Department:** Logistics and Fulfillment

#### Scenario
A parcel travels from the seller's region to the customer's region,
and long routes make delivery slower and more expensive. The logistics team wants to know
**from which region the customers of each region get their orders**, to find the longest routes and the regions that need sellers closer to their customers.

#### Features
| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `seller_region` | categorical | nominal | 4 regions have sellers | North, Northeast, Central-West, Southeast, South |
| `customer_region` | categorical | nominal | all 5 regions | North, Northeast, Central-West, Southeast, South |
| share of orders (calculated) | float | ratio | 0% to 86.2% | 0% to 100% of the customer region's orders |

Both regions were created in the cleaning notebook from the seller and customer states.
If an order has items from several sellers, the seller of the first item is used (cleaning Task 11).

#### Why this chart?
- **The question:** from which region do the customers of each region get their orders?
- **The data:** two categorical variables (seller region and customer region, nominal scale) and one number for each pair of regions: the share of orders.
- **Why a heatmap:** two categorical variables form a table: 5 seller regions × 5 customer regions = 25 cells.
  A heatmap colors every cell by its value, so the main routes are visible at once as the darkest cells,
  and the number written in each cell gives the exact value.
- **Why percentages:** each column adds up to 100% and shows where that region's orders come from.
  With order counts, the Southeast column (206 orders) would be dark and all other regions (5 to 48 orders) pale, so they could not be compared.
- **Why not another chart:** a grouped bar chart would need 25 bars and is hard to read;
  a plain table shows the same numbers, but the eye does not find the pattern as quickly as with color.

#### Visual channels
- **x position (column):** customer region
- **y position (row):** seller region
- **color intensity**, from light yellow to dark red: the share of the customer region's orders
- **text:** the exact percentage in each cell

#### Color palette
`YlOrRd` (yellow, orange, red): a sequential palette for values that only go from low to high.
Darker means a bigger share, so the main routes are the darkest cells.

#### Scale
A linear color scale from 0% to the largest share (86.2%).

#### Library
pandas (`crosstab`) for the table and Seaborn (`heatmap`) for the chart, built on Matplotlib.

#### The chart

![Chart 3 – Heatmap](charts/03_heatmap_seller_to_customer_region.png)

#### Interpretation

**Question:** from which region do the customers of each region get their orders?

**Answer:** **from the Southeast, in every region.** Southeast sellers send 79.2% to 86.2% of the orders of every region,
and the North has no sellers at all. To shorten the longest routes, new sellers should be recruited in the Northeast and the North.

**What the chart shows:**
- **The Southeast row is dark red everywhere:** 250 of the 300 orders come from Southeast sellers.
- **South sellers are second:** they send 18.8% of the orders in their own region and 14.1% of the orders in the Southeast.
- **Outside the Southeast and the South there are almost no sellers.** Customers in the Northeast get only 3.4% of their orders
  (1 of 29) from Northeast sellers, customers in the Central-West none from their own region,
  and there is **no seller at all in the North** (the bottom row is 0 everywhere).
- So almost every parcel to the North, Northeast and Central-West crosses the country from the Southeast.
  This explains why these customers wait longest and pay the most for shipping (Step 3, charts 3 and 5; Chart 2 of this step).
- The North column has only 5 orders: one order is 20%, so its percentages are less reliable than the others.

**For the business:** recruiting sellers in the Northeast and the North would shorten the longest routes,
making delivery faster and cheaper for the customers who wait longest today.
