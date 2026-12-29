# COVID-19 Global Data Analysis & Dashboard

An exploratory data analysis project using Python to examine historical COVID-19 trends across countries and WHO regions. It includes a reproducible Jupyter notebook and a separate interactive Plotly Dash application.

## Project highlights
- Inspects data quality, missing values, and duplicate records.
- Aggregates province/state records to country-level daily totals before country comparisons.
- Separates cumulative totals from daily reported changes.
- Compares monthly reported changes, countries, and WHO regions.
- Provides an interactive country-level dashboard.

## Dataset
The project uses `Data/covid_19_clean_complete.csv`, containing 49,068 rows and 10 columns, covering 22 January 2020 through 27 July 2020, 187 countries/regions, and 6 WHO regions.

`Province/State` has 34,404 missing values because subnational detail is not available for many observations. There are no exact duplicate rows in the supplied file. The source contains 18 negative `Active` values; these are flagged for investigation and are not silently deleted or overwritten.

> This is historical data ending 27 July 2020. It must not be used as current public-health information or medical advice. Preserve the dataset's original source attribution when redistributing it.

## Repository structure
```text
COVID-19-Data-Analysis/
├── Data/
│   └── covid_19_clean_complete.csv
├── Notebooks/
│   └── covid_19_data_analysis.ipynb
├── dashboard.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup
Python 3.10 or newer is recommended.

```bash
git clone https://github.com/DavidAshraf2332/COVID-19-Data-Analysis.git
cd COVID-19-Data-Analysis
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the notebook
```bash
jupyter notebook
```
Open `Notebooks/covid_19_data_analysis.ipynb` and run the cells in order. The notebook searches for the dataset in `Data/` when started from the repository root, or `../Data/` when started from `Notebooks/`.

## Run the interactive dashboard
From the repository root:
```bash
python dashboard.py
```
Open http://127.0.0.1:8050 in your browser and select a country/region. The dashboard runs separately from the notebook, so it does not block notebook execution.

## Analytical methodology and limitations
- Province/state observations are summed to country/date before country-level trends are plotted.
- Cumulative values are not summed across dates. Daily changes are calculated by differencing consecutive cumulative totals.
- Negative daily changes are retained because historical reporting revisions can occur.
- Monthly reported changes are calculated from daily differences, not from summing cumulative snapshots.
- Missing province/state values are retained; they do not automatically indicate invalid country-level records.

## Technologies
Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, Dash, Jupyter Notebook.

## Author
**David Ashraf**  
GitHub: [DavidAshraf2332](https://github.com/DavidAshraf2332)  
LinkedIn: [David Ashraf](https://www.linkedin.com/in/david-ashraf-368132252/)
