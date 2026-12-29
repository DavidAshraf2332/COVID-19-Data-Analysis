# COVID-19 Data Analysis

An exploratory data analysis project that examines the global spread of COVID-19 using historical country- and province-level records. The project uses Python for data cleaning, exploration, aggregation, and visualization, and includes a separate interactive dashboard built with Dash.

> **Dataset period:** 22 January 2020 – 27 July 2020  
> **Dataset size:** 49,068 records across 10 columns  
> **Main tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, and Dash

## Table of contents

- [Project overview](#project-overview)
- [Objectives](#objectives)
- [Dataset](#dataset)
- [Analysis and visualizations](#analysis-and-visualizations)
- [Interactive dashboard](#interactive-dashboard)
- [Repository structure](#repository-structure)
- [Getting started](#getting-started)
- [Technologies](#technologies)
- [Interpretation notes and limitations](#interpretation-notes-and-limitations)
- [Future improvements](#future-improvements)
- [Author](#author)

## Project overview

This project explores a historical global COVID-19 dataset to understand how reported cases, deaths, and recoveries varied across countries and over time.

The work is organized into two parts:

1. **Exploratory analysis:** a Jupyter Notebook that inspects the data, checks data quality, performs aggregations, and creates visualizations.
2. **Interactive dashboard:** a standalone Dash application that lets users select a country and explore its daily confirmed cases, deaths, and recoveries.

The analysis is intended for learning and demonstrating practical data-analysis skills. It is not a real-time COVID-19 tracker.

## Objectives

- Inspect the dataset structure and understand its variables.
- Examine missing values and duplicate records.
- Explore the distribution of reported COVID-19 records across WHO regions and countries.
- Analyze how confirmed cases, deaths, and recoveries change over the reporting period.
- Create visual summaries that make patterns and comparisons easier to explore.
- Build a simple interactive dashboard for country-level time-series exploration.

## Dataset

The project uses the **COVID-19 Clean Complete** dataset stored at:

`Data/covid_19_clean_complete.csv`

It contains 49,068 records and 10 fields covering the period from 22 January 2020 through 27 July 2020.

| Column | Description |
|---|---|
| `Province/State` | Province or state, when reported |
| `Country/Region` | Country or region name |
| `Lat` | Latitude |
| `Long` | Longitude |
| `Date` | Reporting date |
| `Confirmed` | Reported cumulative confirmed cases |
| `Deaths` | Reported cumulative deaths |
| `Recovered` | Reported cumulative recoveries |
| `Active` | Reported active cases |
| `WHO Region` | World Health Organization region |

The source data includes both country-level and province/state-level observations. This matters when calculating country totals: province/state records need to be aggregated appropriately to avoid treating each subregion as a separate country.

## Analysis and visualizations

The notebook, `Notebooks/covid_19_data_analysis.ipynb`, follows an exploratory workflow that includes:

1. **Data loading and inspection** — reading the CSV and reviewing the dataset's dimensions, columns, and sample records.
2. **Data quality checks** — examining missing values and duplicate records.
3. **Regional exploration** — visualizing the distribution of records across WHO regions.
4. **Date-based analysis** — converting reporting dates and examining trends over time.
5. **Country comparison** — exploring country-level records, including a comparison focused on European countries.
6. **Visual exploration** — creating charts, including a bubble chart, to make comparisons and patterns easier to inspect.

The notebook is the primary place to review the full analysis and the code behind each visualization.

## Interactive dashboard

The repository also includes `dashboard.py`, a separate Dash application.

The dashboard provides:

- A country selector.
- A daily confirmed-cases time series.
- A daily deaths time series.
- A daily recoveries time series.

Before plotting, the dashboard combines province/state records into a daily country-level total. This allows the selected country's time series to represent the country as a whole rather than an individual province or state.

### Run the dashboard

From the repository root, install the dependencies and run:

```bash
pip install -r requirements.txt
python dashboard.py
```

Then visit:

```text
http://127.0.0.1:8060
```

Stop the application with `Ctrl + C` in the terminal.

## Repository structure

```text
COVID-19-Data-Analysis/
├── Data/
│   └── covid_19_clean_complete.csv
├── Notebooks/
│   └── covid_19_data_analysis.ipynb
├── dashboard.py
├── requirements.txt
└── README.md
```

## Getting started

### Option 1: Open the notebook in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DavidAshraf2332/COVID-19-Data-Analysis/blob/main/Notebooks/covid_19_data_analysis.ipynb)

The notebook includes logic to locate the CSV locally or clone this public repository when opened directly in Google Colab. The repository must remain public for the direct Colab link and automatic repository access to work.

### Option 2: Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/DavidAshraf2332/COVID-19-Data-Analysis.git
   cd COVID-19-Data-Analysis
   ```

2. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On Windows:

   ```bash
   .venv\\Scripts\\activate
   ```

   On macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Launch Jupyter:

   ```bash
   jupyter notebook
   ```

5. Open `Notebooks/covid_19_data_analysis.ipynb` and run the notebook cells.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data loading, cleaning, and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualizations |
| Dash | Interactive web dashboard |
| Jupyter Notebook | Exploratory analysis and documentation |
| Google Colab | Optional cloud-based notebook environment |

## Interpretation notes and limitations

- **Historical data:** the dataset ends on 27 July 2020. It does not represent current COVID-19 conditions.
- **Cumulative measures:** confirmed cases and deaths are reported as cumulative values. A sum of daily cumulative death counts is not the number of new deaths during a month.
- **Record counts:** the WHO-region and Europe charts in the notebook count dataset records. They should not be interpreted as each region's share of total deaths or total cases.
- **Geographic granularity:** some countries have multiple province/state records. Country-level comparisons should aggregate these records at the appropriate date.
- **Reporting quality:** the dataset may contain missing values, reporting differences, revisions, and unusual values inherited from the original source.
- **Not medical advice:** this project is an educational data-analysis exercise, not a clinical or public-health decision tool.

## Future improvements

Potential next steps for the project include:

- Add a clearly defined analysis of monthly new cases and new deaths using differences between consecutive cumulative reports.
- Improve country-level comparisons by using each country's latest available reporting date.
- Add dashboard filters for date ranges and additional indicators.
- Include selected charts or screenshots in this README to make the results easier to preview.

## Author

**David Ashraf**

- GitHub: [DavidAshraf2332](https://github.com/DavidAshraf2332)
- LinkedIn: [David Ashraf](https://www.linkedin.com/in/david-ashraf-368132252/)
