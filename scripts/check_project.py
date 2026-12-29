"""Lightweight integrity and smoke tests for the COVID-19 project."""
import ast
import csv
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
DATA = ROOT / "Data" / "covid_19_clean_complete.csv"
NOTEBOOK = ROOT / "Notebooks" / "covid_19_data_analysis.ipynb"
DASHBOARD = ROOT / "dashboard.py"

REQUIRED_COLUMNS = {
    "Province/State", "Country/Region", "Lat", "Long", "Date",
    "Confirmed", "Deaths", "Recovered", "Active", "WHO Region",
}


def check_dataset():
    assert DATA.is_file(), f"Dataset is missing: {DATA}"
    with DATA.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - columns
        assert not missing, f"Dataset is missing columns: {sorted(missing)}"
        rows = list(reader)
    assert rows, "Dataset contains no data rows."
    assert len(rows) >= 1000, f"Unexpectedly small dataset: {len(rows)} rows"
    for index, row in enumerate(rows[:100]):
        assert row["Country/Region"].strip(), f"Empty country at sample row {index + 1}"
        assert row["Date"].strip(), f"Empty date at sample row {index + 1}"
        for field in ("Confirmed", "Deaths", "Recovered", "Active"):
            value = row[field].strip()
            assert value, f"Empty {field} value at sample row {index + 1}"
            assert float(value) >= 0, f"Negative {field} value at sample row {index + 1}"
    print(f"PASS: dataset structure and sample values ({len(rows):,} rows)")


def check_notebook():
    assert NOTEBOOK.is_file(), f"Notebook is missing: {NOTEBOOK}"
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    nbformat.validate(notebook)
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert code_cells, "Notebook has no code cells."
    for number, cell in enumerate(code_cells, start=1):
        source = cell.source
        if source.strip():
            try:
                ast.parse(source)
            except SyntaxError as exc:
                raise AssertionError(
                    f"Notebook code cell {number} has invalid Python syntax: {exc}"
                ) from exc
    print(f"PASS: notebook format and Python syntax ({len(code_cells)} code cells)")


def check_dashboard():
    assert DASHBOARD.is_file(), f"Dashboard file is missing: {DASHBOARD}"
    ast.parse(DASHBOARD.read_text(encoding="utf-8"))
    import dashboard

    assert dashboard.countries, "Dashboard loaded no countries."
    figures = dashboard.update_graphs(dashboard.default_country)
    assert len(figures) == 3, "Dashboard callback must return three figures."
    for figure in figures:
        assert len(figure.data) == 1, "Expected one time-series trace per figure."
        assert len(figure.data[0].x) > 0, "Dashboard chart contains no dates."
    print(
        "PASS: dashboard imports and callback returns three populated charts "
        f"for {dashboard.default_country}"
    )


if __name__ == "__main__":
    check_dataset()
    check_notebook()
    check_dashboard()
    print("All project checks passed.")
