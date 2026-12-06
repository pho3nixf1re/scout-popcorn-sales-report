# Example Data

This folder contains a minimal Sales Allocation Detail report demonstrating how
storefront, wagon, individual, and online orders are allocated among scouts, its
expected final output, and an automated output validator. All order types count
toward the scouts' totals.

All scout names, order IDs, and storefront names are fictional. The example
contains no real scout codes, customer details, contact information, or other
production identifiers.

## Files

- **sales_allocation.csv** - Storefront, Wagon, Individual, and Online orders
  for Sept 13, 2025
- **expected_output.csv** - Expected final CSV after applying the 35% share
- **validate.py** - Executes the notebook and compares its output with the
  expected CSV

Each split order has one row per scout. `Amount` repeats the full order total,
while `Scout Allocated Amount` contains the scout's portion.

## How to Use

This example is the **default data source** for the notebook. The configuration
cell defines:

- `allocation_file = 'data-example/sales_allocation.csv'`

Run the notebook as-is to analyze this example, edit the variable to use another
source, or override it from the CLI with Papermill:

```bash
mkdir -p output
papermill popcorn_sales_allocation.ipynb output/example.ipynb \
  -p allocation_file "data-example/sales_allocation.csv"
```

## Validate the Output

From the project root, with the Python dependencies installed, run:

```bash
python data-example/validate.py
```

The validator executes the notebook with `sales_allocation.csv`, writes the
executed notebook to `output/example.ipynb`, and compares the final CSV's scout
names, row order, and numeric amounts with `expected_output.csv`. It exits with
a nonzero status and prints both outputs if they differ.

## Expected Results

With this example data, you should see:
- **Scout C**: $127.50 total share → $44.62 (35%), including a $100 Online order
- **Scout B**: $120 total share → $42.00 (35%), including a $20 Wagon order
- **Scout A**: $102.50 total share → $35.88 (35%), including a $20 Individual order
