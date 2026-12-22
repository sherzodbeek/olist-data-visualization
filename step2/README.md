# Step 2: CSV, JSON and XML with Python

The notebook `step2.ipynb` contains the code. This README explains what it does.

Data source: *Brazilian E-Commerce Public Dataset by Olist* (Kaggle), stored in `data/olist/`.
If the folder is empty, download it from the project root with:

```
kaggle datasets download -d olistbr/brazilian-ecommerce -p data/olist --unzip
```

| File | Department | Source table | Columns | Rows |
|---|---|---|---|---|
| `customers.csv` | Sales and Marketplace Operations | customers (+ order value from order_items) | 6 | 200 |
| `orders.csv` | Logistics and Fulfillment | orders | 7 | 300 |

The 200 customers are the buyers of the first 200 sampled orders, so the two files join on `customer_id`.

## Files

| File | Contents |
|---|---|
| `step2.ipynb` | Creates the two CSV files, reads and prints them, converts `customers.csv` to JSON and XML, and reads and prints those |
| `output/customers.csv` | CSV 1: 200 customers, 6 columns (Sales and Marketplace Operations) |
| `output/orders.csv` | CSV 2: 300 orders, 7 columns (Logistics and Fulfillment) |
| `output/customers.json` | `customers.csv` as JSON |
| `output/customers.xml` | `customers.csv` as XML |

## Task 1: Create two CSV files

**CSV 1: `customers.csv` (Sales and Marketplace Operations)** has 6 columns with different data types and 200 rows:

| Column | Type | Meaning |
|---|---|---|
| `customer_id` | text | Customer key for one order (joins to orders) |
| `customer_unique_id` | text | The same person across repeat orders |
| `customer_zip_code_prefix` | integer | First 5 digits of the postal code |
| `customer_city` | text | City |
| `customer_state` | text (category) | Brazilian state code |
| `order_value` | float | Total paid for the order, price + freight (BRL) |

**CSV 2: `orders.csv` (Logistics and Fulfillment)** has 7 columns and 300 rows. It is the orders table without `order_approved_at`, which is a payment event and belongs to Finance and Payments.

The 300 orders are picked from the Kaggle orders table with a fixed seed (`random_state=42`), so the same orders come out on every run.
Steps 3 and 4 use exactly these 300 orders.

## Task 2: Read both CSV files and print their contents

Both files are read with `pd.read_csv()` and printed in full, together with the data type of every column.
The date columns of `orders.csv` are read as dates (`parse_dates`).

## Task 3: Convert `customers.csv` to JSON and XML

- **JSON:** a list of objects, one per customer.
- **XML:** `<customers>` holds one `<customer>` element per row. `parser="etree"` uses Python's built-in XML library, so `lxml` is not needed.

## Task 4: Read the JSON and XML files and print their contents

The JSON and XML files are read back and printed. XML stores every value as text, so the numeric columns are converted back to numbers.
Finally, both files are compared with the original CSV: they hold exactly the same data.

## How to run

```bash
cd step2
../.venv/bin/jupyter nbconvert --to notebook --execute --inplace step2.ipynb
```

The notebook needs the Kaggle CSV files in `data/olist/` and writes the four files in `output/`.
