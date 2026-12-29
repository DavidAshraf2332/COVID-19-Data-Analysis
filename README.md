# COVID-19 Global Data Analysis & Dashboard

Historical exploratory analysis of the COVID-19 daily country-level dataset (22 Jan–27 Jul 2020), with corrected country aggregation, time-series interpretation, and an interactive Dash dashboard.

## Highlights
- Data quality checks: missing values, duplicates, negative observations, and formula consistency.
- Province/state rows aggregated to country/date before comparisons.
- Global and WHO-region trends.
- Latest-date country rankings (not counts of daily records).
- Daily changes calculated from cumulative series; cumulative values are never summed across dates.
- Standalone Plotly Dash country explorer.

## Dataset
Place `covid_19_clean_complete.csv` in `data/`. The raw CSV is excluded from Git because of its size. Download it with:
```bash
python scripts/download_data.py
```

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook notebooks/covid19_analysis.ipynb
```

Run the dashboard separately:
```bash
python dashboard/app.py
```
Open http://127.0.0.1:8050.

## Structure
- `data/`: local CSV dataset
- `notebooks/`: reproducible EDA notebook
- `dashboard/`: standalone Dash app
- `scripts/`: download and validation utilities
- `.github/workflows/`: automated notebook checks

## Analytical decisions
- Country-level aggregation sums province/state records per country and date.
- Country rankings use the latest available date.
- Cumulative metrics are not summed over time, which would double-count previous observations.
- Negative daily changes and negative Active values are retained as potential reporting revisions, not silently removed.
- The dataset is historical and ends on 27 July 2020; it is not current epidemiological information.
