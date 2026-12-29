# COVID-19 Data Analysis & Interactive Dashboard

A Python-based exploratory data analysis project that examines the global spread and impact of COVID-19 using daily country- and region-level records. The project uses **Pandas** for data handling, **Matplotlib** and **Seaborn** for visual exploration, and **Plotly Dash** for interactive country-level charts.

> **Project status:** This repository currently contains the original Jupyter notebook and its dataset. The notebook is an exploratory project, not a production-ready application. Some original chart calculations and the dashboard launch workflow need further validation before the results should be treated as final.

## Project Objectives

- Explore the progression of confirmed COVID-19 cases, deaths, recoveries, and active cases.
- Inspect dataset structure, summary statistics, missing values, and duplicate records.
- Compare COVID-19 records across WHO regions and countries.
- Examine changes over time using date-based analysis.
- Explore country-level trends through interactive visualizations.

## Dataset

**File:** `covid_19_clean_complete.csv`

The dataset contains daily COVID-19 records from **22 January 2020 to 27 July 2020**, covering **187 countries/regions** and **6 WHO regions**.

| Field | Description |
|---|---|
| `Province/State` | Province or state, when reported; missing for many records |
| `Country/Region` | Country or region name |
| `Lat` | Latitude associated with the record |
| `Long` | Longitude associated with the record |
| `Date` | Observation date |
| `Confirmed` | Cumulative confirmed cases |
| `Deaths` | Cumulative deaths |
| `Recovered` | Cumulative recovered cases |
| `Active` | Active cases as provided/derived in the source data |
| `WHO Region` | WHO regional grouping |

The dataset contains **49,068 rows and 10 columns**. `Province/State` has missing values; these represent unavailable subnational information and should not automatically be interpreted as invalid records. The `Active` field can contain negative values in some records, so inspect and explain these values rather than removing them without justification.

### Data source and attribution

The notebook reads a local CSV file named `covid_19_clean_complete.csv`. Keep the dataset's original source and attribution with the data when redistributing it. If you replace the file with a newer or different dataset, update this section and re-check the analysis because the reported date range and row counts will change.

## Repository Contents

```text
COVID-19-Data-Analysis/
├── README.md
├── covid_19_clean_complete.csv
└── pandas clean_complete with dashboard.ipynb
```

## Tools & Libraries

- Python 3
- Jupyter Notebook / JupyterLab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Dash
- ipywidgets

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/DavidAshraf2332/COVID-19-Data-Analysis.git
cd COVID-19-Data-Analysis
```

### 2. Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install pandas numpy matplotlib seaborn plotly dash ipywidgets notebook jupyterlab
```

### 4. Launch Jupyter

```bash
jupyter notebook
```

Open `pandas clean_complete with dashboard.ipynb` and run the cells in order. Keep `covid_19_clean_complete.csv` in the same directory as the notebook, because the notebook loads it using a relative filename:

```python
pd.read_csv("covid_19_clean_complete.csv")
```

## Analysis Workflow

The supplied notebook includes these main steps:

1. Import the Python libraries used for analysis and visualization.
2. Load the COVID-19 CSV file.
3. Inspect sample records, data types, descriptive statistics, and missing values.
4. Remove the `Province/State` column in the original notebook.
5. Check for duplicate rows.
6. Create date-derived `Year` and `Month` columns.
7. Explore records by WHO region and country.
8. Plot monthly and country-level COVID-19 measures.
9. Define a Dash interface with a country selector and graphs for confirmed cases, deaths, and recoveries.
10. Create an interactive Plotly bubble chart using the country-level records.

## Dashboard

The notebook contains a Dash app with a country dropdown and graphs intended to display confirmed cases, deaths, and recoveries for the selected country. The original notebook also includes an `ipywidgets`-based interactive bubble-chart section.

The Dash server is started from inside the notebook in the original version. Depending on the Jupyter environment, this may block the notebook or require running the app separately. The dashboard workflow has not yet been packaged as a standalone application.

## Important Analytical Notes

The notebook is an original exploratory analysis and its calculations should be reviewed before using its charts as evidence:

- Some original regional and country comparisons use the **number of rows** (`count`) rather than the **sum of deaths**. These measure observation frequency, not total deaths.
- The original monthly deaths chart sums daily cumulative death totals. Summing cumulative values across dates can overstate the monthly total; use daily changes when calculating newly reported deaths by month.
- Country-level comparisons should aggregate province/state records to country and date first when the analytical question is about countries.
- Cumulative measures (confirmed cases, deaths, and recoveries) should be clearly distinguished from daily new counts.
- Negative `Active` values and missing province/state entries should be investigated and documented rather than silently discarded.

These are review notes about the supplied notebook, not claims that the original notebook has already been corrected.

## Possible Future Improvements

- Refactor the notebook into reusable analysis functions and a separate dashboard application.
- Correct aggregation logic for regional, country, and monthly comparisons.
- Add daily-new-case and daily-new-death metrics alongside cumulative totals.
- Add clear labels, units, date filters, and explanatory annotations to every chart.
- Add a `requirements.txt`, `.gitignore`, and a reproducible data-download or data-acquisition guide.
- Save selected charts in an `images/` directory and embed them in this README.
- Add automated checks for data quality and notebook execution.

## Author

**David Ashraf**

- GitHub: [DavidAshraf2332](https://github.com/DavidAshraf2332)
- LinkedIn: [David Ashraf](https://www.linkedin.com/in/david-ashraf-368132252/)

---

*This project is intended for educational and portfolio purposes. It analyzes historical data and should not be used as a source of current public-health statistics or medical advice.*
