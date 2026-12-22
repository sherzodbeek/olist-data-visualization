# Step 3: Visualization charts

Nine charts of the Olist project data. Each chart answers a different business question for one department.
Every chart has its own notebook with the code. This README describes every chart: the scenario, the features (data type, scale, range and domain), why that chart was chosen, the library and the interpretation.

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

## Data preparation

`00_data_preparation.ipynb` builds the dataset used by the nine chart notebooks, so it must run first.

The data is the **300 orders prepared in Step 2** (`step2/output/orders.csv`).
For the same 300 orders we look up extra columns in the original Kaggle files (`data/olist/`), matching rows by `order_id` and `customer_id`.
No rows are sampled, removed or invented.

| File | What we take from it | Department |
|---|---|---|
| `step2/output/orders.csv` | the 300 orders: status and dates | Logistics and Fulfillment |
| `olist_customers_dataset.csv` | customer state | Sales and Marketplace Operations |
| `olist_order_items_dataset.csv` | product price and freight (shipping) cost | Sales / Logistics |
| `olist_order_payments_dataset.csv` | number of installments | Finance and Payments |
| `olist_order_reviews_dataset.csv` | review score (1 to 5 stars) | Customer Experience |

### One row per order

An order can contain several items and several payments, and a few orders have two reviews.
Before joining, each table is reduced to **one row per order**:
- **items:** add up the price and the freight of all items in the order;
- **payments:** take the largest number of installments used for the order;
- **reviews:** keep the newest review (the customer's final opinion).

### Join the tables

The missing values are expected:
- 5 orders are not delivered yet (2 shipped, 1 invoiced) or were canceled (2), so they have no delivery date;
- 2 delivered orders have no review.

Every order found its customer, items and payment.

### Clean the data and create new features

- **Dates:** the CSV files store dates as text, so they are converted to real dates.
- **Money:** all amounts are in Brazilian reais (R$), rounded to cents.
- **Durations:** all in days, so they can be compared directly.
- **Region:** each state is mapped to one of Brazil's five regions.

#### Check against Step 2
Step 2's `customers.csv` already contains the state and the order value of 200 of these customers.
Our values must be the same.

### Features: data type, scale, range and domain

| Feature | Data type | Scale | Unit | Domain (possible values) | Used in chart |
|---|---|---|---|---|---|
| `order_status` | categorical | nominal | none | delivered, shipped, invoiced, canceled, … | 2, 3, 7 (delivered only) |
| `customer_state` | categorical | nominal | none | 27 Brazilian state codes (SP, RJ, …) | 5, 9 |
| `customer_region` | categorical | nominal | none | North, Northeast, Central-West, Southeast, South | 3 |
| `price` | float | ratio | R$ | > 0 | – |
| `freight_value` | float | ratio | R$ | ≥ 0 | 5 |
| `order_value` | float | ratio | R$ | > 0 (price + freight) | 1, 4 |
| `payment_installments` | integer | ratio (count) | installments | 1 to 24 | 4 |
| `review_score` | integer | ordinal | stars | 1, 2, 3, 4, 5 | 7 |
| `purchase_month` | date/time | interval | month | Oct 2016 to Aug 2018 | 8 |
| `purchase_weekday` | categorical | ordinal | none | Monday to Sunday | 6 |
| `purchase_hour` | float | interval | hours | 0 to 24 (14.5 = 14:30) | 6 |
| `delivery_days` | float | ratio | days | ≥ 0 | 2, 3 |
| `promised_days` | float | ratio | days | ≥ 0 | 2 |
| `delay_days` | integer | interval | days | any whole number: above 0 late, 0 or below on time | 7 |

`review_score` and `delay_days` are whole numbers, but pandas shows them as 5.0 or -13.0: a column with missing values (NaN) is stored as float.

The notebook prints the observed range of every numeric feature with `describe()`; the section of each chart below lists the observed range of its own features.

## The nine charts

Every chart notebook starts with `plt.style.use("default")` and `sns.set_theme(style="whitegrid")`: the first stops a dark editor theme from changing the chart colors, the second gives a white background with light grid lines.

### Chart 1 – Histogram: how much do customers spend per order?

Notebook: [`01_histogram.ipynb`](01_histogram.ipynb)

**Department:** Sales and Marketplace Operations

#### Scenario
The sales team wants to know the value of a typical order: how much most customers spend, and how rare very expensive orders are.
This helps to set a minimum order value for promotions such as free shipping.

#### Features
| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `order_value` | float | ratio | R$ 18.22 to R$ 1,562.57 | any amount above 0, in Brazilian reais (R$) |

#### Why a histogram?
Order value is one continuous number. A histogram puts the orders into price ranges (bins) and shows how many orders fall into each range,
so we see where most orders are and how long the tail of expensive orders is.

#### Why a logarithmic x-axis?
The most expensive order is 86 times the cheapest one. On a normal axis almost all orders would be squeezed into the first few bars on the left.
On a log axis every step **multiplies** the value (R$ 20 → 50 → 100 → 200 → 500 → 1,000), so cheap and expensive orders are both readable.
The bins are equally wide on the log axis, and the dashed line marks the median.

#### Library
Seaborn (`histplot` with `log_scale=True`), built on Matplotlib.

#### The chart

![Chart 1 – Histogram](charts/01_histogram_order_value.png)

#### Interpretation

- **The typical order costs about R$ 108** (the median). Half of all orders cost between R$ 58 and R$ 182.
- **189 of the 300 orders (63%) cost between R$ 50 and R$ 200.** These are the tallest bars in the middle of the chart.
- **Expensive orders are rare:** only 15 orders cost more than R$ 500, and the largest is R$ 1,563.
- The mean (R$ 163) is much higher than the median, because a few expensive orders pull it up. The median describes the typical customer better.
- **Effect of the log scale:** the same distance on the x-axis means the same *ratio*, so the gap from R$ 50 to 100 looks as wide as the gap from R$ 100 to 200.
  With the log axis the orders form one clear hill; with a normal axis the first two bars would hold most of the orders and everything above R$ 300 would look empty.
- **For the business:** a free-shipping or discount threshold would affect most customers if it is set in the R$ 100 to R$ 200 range, where most orders already are.

### Chart 2 – Density plot: does Olist deliver faster than it promises?

Notebook: [`02_density_plot.ipynb`](02_density_plot.ipynb)

**Department:** Logistics and Fulfillment

#### Scenario
At checkout every customer sees a promised (estimated) delivery date. The logistics team wants to compare
**how long delivery actually takes** with **how long customers are told it will take**.

#### Features
Only the 295 delivered orders are used, because the other 5 have no delivery date.

| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `delivery_days` | float | ratio | 1.15 to 68.84 days | 0 days or more (purchase → delivered) |
| `promised_days` | float | ratio | 4.48 to 55.34 days | 0 days or more (purchase → promised date) |
| `order_status` | categorical | nominal | delivered | used only as a filter |

#### Why a density plot?
We compare **two features** measured in the same unit (days). A density plot draws each distribution as a smooth curve,
so the two curves can be put on one chart and compared directly; two overlapping histograms would be harder to read.
The area under each curve is 1, so the height shows where the orders are concentrated.

#### Library
Seaborn (`kdeplot`), built on Matplotlib.

#### The chart

![Chart 2 – Density plot](charts/02_density_delivery_vs_promised.png)

#### Interpretation

- **Actual delivery takes about 11 days** (median 10.85 days); most orders arrive within 5 to 15 days.
- **The promised time is about 24 days** (median 24.23 days), more than twice as long as the real delivery time.
- The peaks are far apart: the blue curve is highest at about 8 days, the orange curve at about 24 days.
- Because of this safety margin, **272 of the 295 orders (92%) arrived on or before the promised date.**
- The blue curve has a long tail to the right: a few orders took 30 to 69 days. These are the orders that broke the promise.
- **For the business:** the estimates are very cautious. A long promised time protects against late deliveries,
  but a customer who sees "24 days" at checkout may buy somewhere else. A shorter estimate would still be met by most orders.

### Chart 3 – Box plot: which regions wait longest for their orders?

Notebook: [`03_box_plot.ipynb`](03_box_plot.ipynb)

**Department:** Logistics and Fulfillment

#### Scenario
Brazil is a very large country. The logistics team wants to know whether customers in some regions wait much longer than others,
to decide where faster carriers or local warehouses would help most.

#### Features
Only the 295 delivered orders are used.

| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `customer_region` | categorical | nominal | 5 regions | North, Northeast, Central-West, Southeast, South |
| `delivery_days` | float | ratio | 1.15 to 68.84 days | 0 days or more |

#### Why a box plot?
We **compare five groups** (regions) on one numeric feature. A box plot shows for every group the median (line in the box),
the middle 50% of orders (the box), the normal range (the whiskers) and unusual orders (single points),
so the regions can be compared side by side in one chart.

#### Library
Seaborn (`boxplot`), built on Matplotlib.

#### The chart

![Chart 3 – Box plot](charts/03_boxplot_delivery_by_region.png)

#### Interpretation

- **The Southeast is the fastest region:** the median order arrives in 8.9 days. It is also the region with by far the most orders (203 of 295).
- The **Central-West** (12.1 days) and the **South** (13.1 days) wait about 3 to 4 days longer.
- The **Northeast** and the **North** wait longest, almost 16 days (median 15.9 days), nearly twice as long as the Southeast.
- A quarter of the Southeast orders arrive within 6 days. In the Northeast and the North, even the fastest quarter of orders needs 12 to 13 days.
- The Southeast has many single points above its whisker (25 to 57 days): with 203 orders, some problem orders always appear.
  The longest delivery of all (69 days) went to the Northeast.
- The North has only 5 orders in our data, so its box is less reliable than the others.
- **For the business:** most sellers ship from the Southeast (especially São Paulo), so distance explains the pattern.
  Faster carriers or a warehouse closer to the Northeast would shorten the longest waits.

### Chart 4 – Violin plot: are bigger orders paid in more installments?

Notebook: [`04_violin_plot.ipynb`](04_violin_plot.ipynb)

**Department:** Finance and Payments

#### Scenario
In Brazil many customers split a credit-card payment into monthly installments (*parcelamento*).
The finance team wants to know how the order value differs between customers who pay at once and customers who pay in many installments.

#### Features
| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `payment_installments` | integer | ratio (count) | 1 to 12 | 1 to 24 installments |
| `installments` (new, grouped) | categorical | ordinal | 4 groups | 1, 2–3, 4–6, 7–12 installments |
| `order_value` | float | ratio | R$ 18.22 to R$ 1,562.57 | any amount above 0, in R$ |

The number of installments is grouped into four groups, because some exact values (9, 12) have only one order.

#### Why a violin plot?
We **compare four groups**, and we want to see the whole shape of each distribution, not only the median.
A violin is wide where many orders have that value and thin where there are few. The dashed lines inside show the quartiles (the middle one is the median).

#### Why a logarithmic y-axis?
Order values go from R$ 18 to R$ 1,563. On a normal axis the violins would be flat at the bottom with long thin spikes above them.
On the log axis each step multiplies the value (R$ 50 → 100 → 200), so all four shapes are readable.

#### Library
Seaborn (`violinplot` with `log_scale=True`), built on Matplotlib.

#### The chart

![Chart 4 – Violin plot](charts/04_violin_order_value_by_installments.png)

#### Interpretation

- **The more installments, the bigger the order.** The median order value rises from R$ 66 (paid at once)
  to R$ 123 (2–3 installments), R$ 126 (4–6) and **R$ 217 (7–12 installments)**, more than three times the single-payment median.
- **Half of all orders (149 of 300) are paid at once.** Their violin is widest at the bottom, around R$ 50 to R$ 70: small orders are rarely split.
- The 7–12 group sits highest; its middle half lies between R$ 164 and R$ 535.
- The groups still overlap: some expensive orders are paid at once (the largest order, R$ 1,563, was paid in one installment), so price is not the only reason to split a payment.
- **Effect of the log scale:** equal distances mean equal ratios, so we can see that the 7–12 group is about three times higher than the first group.
  On a normal axis the four violins would be squeezed under R$ 300.
- **For the business:** customers use installments to afford bigger purchases. Offering interest-free installments could help to sell higher-priced products.

### Chart 5 – Dot plot: where do customers pay the most for shipping?

Notebook: [`05_dot_plot.ipynb`](05_dot_plot.ipynb)

**Department:** Logistics and Fulfillment (freight) and Sales

#### Scenario
Every order includes a freight (shipping) cost paid by the customer. High shipping costs can stop customers from buying.
The logistics team wants to compare the **average freight cost per order in each state**.

#### Features
| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `customer_state` | categorical | nominal | 20 states; 11 with at least 5 orders | 27 Brazilian state codes |
| `freight_value` | float | ratio | R$ 0.00 to R$ 145.99 per order | R$ 0 or more |

Only states with **at least 5 orders** are shown, because an average of 1 to 4 orders is not reliable.
State codes: SP São Paulo, ES Espírito Santo, DF Federal District (Brasília), GO Goiás, PR Paraná, SC Santa Catarina,
MG Minas Gerais, RS Rio Grande do Sul, RJ Rio de Janeiro, BA Bahia, CE Ceará.

#### Why a dot plot?
We compare **one number (the average) across many groups** (11 states). A dot plot shows each average as a single dot on a common scale.
Sorted from lowest to highest, it is easy to see which states pay more, and it uses less ink than a bar chart.

**Scale:** a normal (linear) x-axis that starts at R$ 0, so the distance of a dot from the left edge is proportional to the cost:
a dot twice as far from the left edge means twice the cost. A log scale is not needed, because all averages lie between R$ 16 and R$ 32.

#### Library
Matplotlib (`scatter`), with the averages calculated in pandas.

#### The chart

![Chart 5 – Dot plot](charts/05_dotplot_freight_by_state.png)

#### Interpretation

- **São Paulo (SP) has the cheapest shipping: R$ 16.29 per order on average**, well below the average of all orders (R$ 22.35).
  SP is also the biggest market, with 124 of the 300 orders.
- **Ceará (CE), in the far Northeast, pays the most: R$ 31.36**, almost twice as much as São Paulo.
- The other nine states are close to each other, between R$ 22 and R$ 27. Bahia (BA, Northeast) is the second most expensive.
- Shipping is cheapest close to São Paulo, because most Olist sellers are located in São Paulo state, so the parcels travel a shorter distance.
- **For the business:** customers far from São Paulo pay more for the same product. Free or discounted shipping for distant states,
  or sellers in other regions, could make Olist more attractive there.

### Chart 6 – Strip plot: when during the week do customers place orders?

Notebook: [`06_strip_plot.ipynb`](06_strip_plot.ipynb)

**Department:** Sales and Marketplace Operations

#### Scenario
The sales team wants to know **on which days and at what time of day** customers buy,
to choose the best time for promotions, e-mails and customer-support shifts.

#### Features
| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `purchase_weekday` | categorical | ordinal | Monday to Sunday | 7 days of the week |
| `purchase_hour` | float | interval | 0.02 to 23.92 | 0 to 24 hours (14.5 = 14:30, Brasília time) |

#### Why a strip plot?
We want to see **every single order** and compare **seven groups** (weekdays). A strip plot draws one mark per order along a line for each weekday,
so we see both how many orders each day has and at what times they happen, including the empty night hours.
Each order is drawn as a short vertical line exactly at its purchase time (`jitter=False`, so nothing is moved at random).

#### Library
Seaborn (`stripplot`), built on Matplotlib.

#### The chart

![Chart 6 – Strip plot](charts/06_stripplot_purchase_time_by_weekday.png)

#### Interpretation

- **Customers buy from about 08:00 until midnight on every day of the week.** The marks are dense from late morning to late evening.
- **The night is almost empty:** only 16 of the 300 orders were placed between 00:00 and 08:00, and none between 02:00 and 05:00.
- **Tuesday (56 orders) and Wednesday (58) are the busiest days.** Saturday has the fewest (32); Monday, Friday and Sunday have 35 to 37.
- The evening (18:00 to 24:00) is almost as busy as the afternoon, so many customers shop after work.
- **For the business:** promotions and e-mails work best early in the week and in the late afternoon or evening.
  Customer support needs the most staff in the evening, and almost no one is needed at night.

### Chart 7 – Swarm plot: do late deliveries get low review scores?

Notebook: [`07_swarm_plot.ipynb`](07_swarm_plot.ipynb)

**Department:** Customer Experience (with Logistics)

#### Scenario
After delivery Olist asks every customer for a review from 1 to 5 stars. All sellers share the Olist Store reputation,
so low scores hurt everyone. The customer-experience team wants to know **whether customers who received their order late give lower scores**.

#### Features
Only delivered orders with a review are used (293 orders).

| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `review_score` | integer | ordinal | 1 to 5 stars | 1, 2, 3, 4, 5 |
| `delay_days` | integer | interval | −45 to +35 days | any whole number of days; 0 = the promised date |
| `delivery` (new) | categorical (Boolean) | nominal | 2 values | "Late" (delay above 0) or "On time" |

#### Why a swarm plot?
We want to see **every order** in **five groups** (review scores) and its delay. A swarm plot places the points side by side so that none of them overlap,
so the number of points also shows how many orders got each score. The position of every point is calculated, not random.
Coloring the late orders red makes the comparison of two groups (late and on time) visible in the same chart.

#### Library
Seaborn (`swarmplot`), built on Matplotlib.

#### The chart

![Chart 7 – Swarm plot](charts/07_swarmplot_delay_by_review_score.png)

#### Interpretation

- **Late orders get much lower scores:** their average review is **2.26 stars**, compared with **4.35 stars** for orders delivered on time.
- **Most red points are at 1 and 2 stars:** 14 of the 23 late orders (61%) got 1 or 2 stars. Only 2 late orders got 5 stars.
- For on-time orders it is the other way round: only 21 of the 270 (8%) got 1 or 2 stars, and the big swarm at 5 stars (179 orders) is almost completely blue.
- The 4-star and 5-star swarms are centred about 14 days *before* the promised date: most satisfied customers got their order well before the promise.
- Some on-time orders still got 1 star, so delivery is not the only reason for a bad review (product quality, for example, also matters).
- **For the business:** keeping the delivery promise is one of the strongest ways to protect the shared Olist Store reputation.

### Chart 8 – Bar chart: how did the number of orders change month by month?

Notebook: [`08_bar_chart.ipynb`](08_bar_chart.ipynb)

**Department:** Sales and Marketplace Operations

#### Scenario
Management wants to see **how sales developed over time**: is the shop growing, and are there months with unusually many orders?

#### Features
| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `purchase_month` | date/time | interval | Oct 2016 to Aug 2018 | calendar months (YYYY-MM) |
| number of orders (counted) | integer | ratio | 0 to 25 per month | 0 or more |

#### Why a bar chart?
We compare a **count across categories in time order** (months). Each bar is one month, and the bar height is the number of orders,
which is easy to read and compare. Months without orders are kept as empty bars, so the time axis has no gaps.

#### Library
Matplotlib (`bar`), with the counts calculated in pandas.

#### The chart

![Chart 8 – Bar chart](charts/08_bar_monthly_orders.png)

#### Interpretation

- **The shop grew strongly:** in 2017 there were 11 orders per month on average (133 orders in 12 months);
  from January to August 2018 there were about 20 per month (164 orders in 8 months).
- The first months are almost empty: 3 orders in October 2016 and **none in November and December 2016**, when Olist was just starting.
- **November 2017 has 25 orders, the highest month of 2017**, more than three times October (7) and well above December (15). November is the month of the Black Friday sales.
- In 2018 the number of orders stays high, between 16 and 25 per month; March 2018 reaches the same 25 orders as Black Friday 2017.
- **For the business:** sales grow over time and peak around Black Friday, so stock, carriers and support should be prepared for November.

### Chart 9 – Bar chart with a logarithmic scale: where do the customers live?

Notebook: [`09_log_bar_chart.ipynb`](09_log_bar_chart.ipynb)

**Department:** Sales and Marketplace Operations

#### Scenario
The sales team wants to know **how the orders are spread over Brazil's states**: which states are the main markets
and which states are almost not reached yet.

#### Features
| Feature | Data type | Scale | Observed range | Domain |
|---|---|---|---|---|
| `customer_state` | categorical | nominal | 20 states | 27 Brazilian state codes |
| number of orders (counted) | integer | ratio | 1 to 124 per state | 0 or more |

The 7 states without any order in our data are not shown, because a log scale cannot show 0.

#### Why a bar chart with a logarithmic scale?
The counts are very different: São Paulo has 124 orders, but 7 states have only 1 or 2.
On a **normal (linear) scale** the São Paulo bar would fill the chart and a state with 1 order would get a bar 124 times shorter,
only a few pixels long, so the small states could not be compared.
On a **logarithmic scale** every step multiplies the value (1 → 10 → 100), so a state with 2 orders is clearly twice a state with 1,
and small and large states fit in one readable chart.
A log axis cannot start at 0 (the logarithm of 0 does not exist), so the axis starts at 0.5 and a state with 1 order still gets a visible bar.

**How it changes the interpretation:** on the log scale the *length* of a bar is no longer proportional to the number of orders.
Equal distances mean equal *ratios*: from 1 to 10 orders is as long as from 10 to 100. To read exact values, use the numbers next to the bars.

#### Library
Matplotlib (`barh`, `set_xscale("log")`), with the counts calculated in pandas.

#### The chart

![Chart 9 – Bar chart with a logarithmic scale](charts/09_logbar_orders_by_state.png)

#### Interpretation

- **São Paulo (SP) is by far the biggest market: 124 of the 300 orders (41%).** Rio de Janeiro (50) and Minas Gerais (25) follow;
  these three Southeast states together have two thirds of all orders.
- **The orders are very unequal:** 7 states have only 1 or 2 orders, and 7 of Brazil's 27 states have none at all.
- **Thanks to the log scale every state is readable:** SP has about 2.5 times as many orders as RJ, RJ twice as many as MG,
  and the small states are clearly separated (3, 2 and 1 orders). On a linear scale these small bars would be almost invisible.
- **Read the numbers, not the bar lengths:** on the log scale the SP bar is not 124 times longer than the TO bar.
  Equal distances mean equal ratios, so the log scale is good for comparing ratios and small values, not for seeing each state's share of the total.
- **For the business:** Olist depends heavily on the Southeast. The North and Northeast are large regions with very few orders,
  so they are the biggest opportunity for growth (and, as charts 3 and 5 show, they need faster and cheaper delivery first).
