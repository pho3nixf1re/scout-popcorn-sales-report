# Popcorn Sales Reports

This project totals popcorn fundraiser sales allocated to each scout and
calculates the Pack's 35% share.

## Project Overview

The notebook uses the Trail's End **Sales Allocation Detail** report, which
already contains each scout's share of split orders. It:

- Includes all order types, including **Storefront**, **Wagon**, **Individual**,
  and **Online**
- Sums **Scout Allocated Amount** per scout
- Applies the Pack's **35%** share to calculate amounts owed to scouts

The separate Master Shift and Sales Transaction reports are no longer required.

## Input

Provide one CSV exported from the **Sales Allocation Detail** report on the
[Trail's End Leader Reports page](https://admin.trails-end.com/leader/reports).
If the report is downloaded as XLSX, remove any report title and spacing rows
when exporting to CSV so the column headers are in the first row.

### Key Columns

- `Date` - Order date
- `Order ID` - Unique transaction ID; split orders have multiple rows
- `Order Type` - `Storefront`, `Wagon`, `Individual`, or `Online`
- `Status` - Order status
- `Scout Name` - Scout receiving the allocation
- `Amount` - Full order amount, repeated on each scout's split rows
- `Scout Allocated Amount` - The scout's allocated portion of the order
- `Split Method` - `Shift` or `Individual`
- `Storefront Name`, `Storefront Reservation`, and `Shift` - Storefront details

The notebook requires `Order ID`, `Order Type`, `Scout Name`, `Amount`, and
`Scout Allocated Amount`. It sums only `Scout Allocated Amount`; summing
`Amount` would count split orders more than once.

## Environment Setup

See the dev container for a portable development environment, or install the
Python dependencies locally.

### Prerequisites

- Python 3.11+
- pip

### Local Installation

1. **Clone or download the repository**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Docker / Dev Container

1. Install Docker and the **Dev Containers** extension in VS Code.
2. Open the project and select **Reopen in Container**.
3. The container installs the dependencies, configures Jupyter on port 8888,
   and installs the Python and Jupyter VS Code extensions.

### Use Nix Flakes

1. Install Nix with Flakes enabled.
2. Run `nix develop` to enter a shell with Python, pandas, Jupyter, and Papermill available.
3. Run `nix run` to execute the notebook with the example input.

## Usage

### Interactive Notebook

1. Start Jupyter:
   ```bash
   jupyter notebook popcorn_sales_allocation.ipynb
   ```
2. The configuration cell defaults to:
   ```python
   allocation_file = 'data-example/sales_allocation.csv'
   ```
3. Edit that value if needed, then run all cells. No input widgets are used.

### CLI with Papermill

Pass the report path directly from the command line. Quote paths containing
spaces:

```bash
mkdir -p output
papermill popcorn_sales_allocation.ipynb output/popcorn_sales_allocation.ipynb \
  -p allocation_file "data/Sales_Allocation_Detail_Pack_271.csv"
```

Papermill overrides the tagged parameter cell, executes the notebook, and saves
an executed copy under `output/` without changing the source notebook.

`allocation_file` accepts a local path, absolute path, or HTTP/HTTPS URL. Run
`papermill --help-notebook popcorn_sales_allocation.ipynb` to inspect the
available notebook parameters.

### Nix / Command Line

With Nix flakes enabled, execute the notebook with the example input:

```bash
nix run
```

To specify a notebook, executed-notebook path, and allocation report:

```bash
nix run -- \
  popcorn_sales_allocation.ipynb \
  output/popcorn_sales_allocation.ipynb \
  data/Sales_Allocation_Detail_Pack_271.csv
```

Run `nix develop` to enter a shell with Python, pandas, Jupyter, and Papermill
available.

## Output

The notebook generates:

- `scout_totals` - Total allocated sales per scout across all order types
- `scout_totals_pct` - Amount owed per scout after applying the Pack's 35% share

The final output is displayed as CSV for copying and exporting.

## Testing

Install the Python dependencies, then run the example regression test from the
project root:

```bash
python data-example/validate.py
```

The validator uses Papermill to execute the notebook with
`data-example/sales_allocation.csv` and compares the final CSV's scout names,
row order, and numeric amounts against `data-example/expected_output.csv`.
The executed notebook is written to `output/example.ipynb`. The example uses
only fictional scout names, order IDs, and storefront names, with no production
contact details or customer information.

A successful run ends with:

```text
Validated 3 scouts against data-example/expected_output.csv.
```

A mismatch exits with a nonzero status and prints both the expected and actual
CSV. If an intentional notebook change alters the output, review the new result
and update `data-example/expected_output.csv` accordingly. The same command can
be run inside `nix develop`.

## Notes

- All order types are included so scouts receive credit for all their sales.
- Multiple allocation rows per order are expected and must not be deduplicated.
- Trail's End rounds allocations per order, so totals can differ by a few cents
  from the previous shift-level calculation.
- The allocation report uses the scout names supplied by Trail's End and does
  not include the contact fields from the Master Shift report.

## Dependencies

See `requirements.txt` for pip dependencies and `flake.nix` for the Nix
environment.
