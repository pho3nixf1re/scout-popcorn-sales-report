#!/usr/bin/env python3
"""Execute the example notebook and validate its final CSV output."""

import csv
import io
import json
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_DIR = ROOT / "data-example"
INPUT = EXAMPLE_DIR / "sales_allocation.csv"
EXPECTED = EXAMPLE_DIR / "expected_output.csv"
EXECUTED_NOTEBOOK = ROOT / "output" / "example.ipynb"


def parse_output(text):
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames != ["Scout Name", "Scout Share"]:
        raise ValueError(f"Unexpected CSV columns: {reader.fieldnames}")
    return [
        (row["Scout Name"], Decimal(row["Scout Share"]))
        for row in reader
    ]


def final_stdout(notebook_path):
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    streams = [
        "".join(output.get("text", []))
        for cell in notebook["cells"]
        for output in cell.get("outputs", [])
        if output.get("output_type") == "stream"
        and output.get("name") == "stdout"
    ]
    if not streams:
        raise ValueError("The executed notebook produced no CSV on stdout.")
    return streams[-1]


def main():
    EXECUTED_NOTEBOOK.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            sys.executable,
            "-m",
            "papermill",
            str(ROOT / "popcorn_sales_allocation.ipynb"),
            str(EXECUTED_NOTEBOOK),
            "-p",
            "allocation_file",
            str(INPUT),
        ],
        cwd=ROOT,
        check=True,
    )

    actual_text = final_stdout(EXECUTED_NOTEBOOK)
    expected_text = EXPECTED.read_text(encoding="utf-8")
    actual = parse_output(actual_text)
    expected = parse_output(expected_text)

    if actual != expected:
        print("Example output does not match expected output.", file=sys.stderr)
        print(f"\nExpected:\n{expected_text}", file=sys.stderr)
        print(f"\nActual:\n{actual_text}", file=sys.stderr)
        return 1

    print(f"Validated {len(actual)} scouts against {EXPECTED.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
