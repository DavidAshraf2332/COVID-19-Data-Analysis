# COVID-19 Data Analysis

An exploratory data-analysis project using historical COVID-19 records from 22 January 2020 to 27 July 2020. The repository contains the original notebook analysis, a clearly separated improved analysis, and an interactive Dash dashboard.

> **Dataset:** 49,068 records · 10 columns  
> **Period covered:** 22 January 2020 – 27 July 2020  
> **Main tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, Dash, and Jupyter

## Project overview

This project explores reported COVID-19 cases, deaths, recoveries, and their changes across countries, WHO regions, and time.

The project has two development stages:

- **ORIGINAL:** the initial exploratory analysis is preserved in the notebook. Its original code and charts are retained so the development history remains visible.
- **UPDATE:** a new analysis section was added after the original work. It corrects the aggregation and interpretation issues while keeping the original cells unchanged. Updated code uses separate variables (such as `df_update` and `country_daily_update`) so it does not overwrite the original analysis.

The project also includes a separate interactive dashboard in `dashboard.py`.

### Live Dashboard

**Explore the interactive dashboard online:** [Open COVID-19 Country Dashboard](https://covid-19-data-analysis-24tq.onrender.com)

The dashboard is publicly accessible. On Render's free instance, it may take around a minute to wake up after a period of inactivity.

## Dataset

The CSV file is stored at:

`Data/covid_19_clean_complete.csv`

It contains 49,068 records and 10 fields.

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

The dataset contains both country-level and province/state-level records. Missing values in `Province/State` are expected for observations reported at the country level, so the updated analysis retains this column rather than dropping it.

**Data source and attribution:** the filename and structure match the cleaned COVID-19 dataset distributed in [imdevskp/covid_19_jhu_data_web_scrap_and_cleaning](https://github.com/imdevskp/covid_19_jhu_data_web_scrap_and_cleaning), whose project documentation identifies JHU CSSE and Worldometer as source datasets. The underlying [JHU CSSE COVID-19 repository](https://github.com/CSSEGISandData/COVID-19) states that its data is licensed under **CC BY 4.0** and requests attribution to the COVID-19 Data Repository by JHU CSSE. Because this repository contains a cleaned/derived CSV, users should also review the intermediary project's documentation and confirm its terms before redistributing that exact file.

## Notebook: original work and updates

Open `Notebooks/covid_19_data_analysis.ipynb` to review both stages.

### ORIGINAL — preserved

The original section keeps the initial workflow and visualizations. It is preserved as a record of the first version, including the original row-count charts and the original monthly cumulative-deaths calculation.

These original calculations have important limitations:

- Counting rows by WHO region or country does not measure the number of cases or deaths.
- Sorting individual province/state rows can make one country appear multiple times.
- Summing daily cumulative deaths repeatedly counts deaths already included in previous days.

### UPDATE — improved analysis

The updated section addresses those limitations without replacing the original cells:

1. **Preserves the raw geographic detail:** reloads the CSV into a separate DataFrame and keeps `Province/State`.
2. **Aggregates correctly:** combines province/state observations by country and reporting date before country-level comparisons.
3. **WHO regional comparison:** compares each region's share of the latest reported confirmed cases, deaths, and recoveries instead of counting rows.
4. **Top 5 Europe comparison:** ranks European countries by cumulative confirmed cases on the latest reporting date in the dataset.
5. **Monthly new cases and deaths:** calculates changes between consecutive daily cumulative reports, then sums those changes by month.
6. **Corrected bubble chart:** uses one latest-date aggregated value per country, so the top countries are not distorted by multiple province/state rows.

The updated monthly changes can include negative values when the source data contains reporting corrections. Such corrections are retained rather than silently removed.

## Interactive dashboard

The standalone Dash application lets users select a country and explore three time series:

- Cumulative confirmed cases
- Cumulative reported deaths
- Cumulative reported recoveries

**UPDATE:** the dashboard aggregates province/state rows into daily country totals, sorts dates chronologically, clarifies the chart labels, and handles invalid country selections safely.

### Run the dashboard

From the repository root:

```bash
pip install -r requirements.txt
python dashboard.py
```

Open:

```text
http://127.0.0.1:8060
```

Stop the server with `Ctrl + C`.

### Deploy online with Render

This repository includes a `render.yaml` Blueprint and a production WSGI server configuration.

1. Sign in to [Render](https://render.com/) using your GitHub account.
2. In the Render dashboard, choose **New +** → **Blueprint**.
3. Select the `DavidAshraf2332/COVID-19-Data-Analysis` repository and its `main` branch.
4. Render will detect `render.yaml`. Review the service settings and choose **Apply**.
5. Wait for the first deployment to finish, then open the public `.onrender.com` URL shown on the service page.

The deployment starts the Dash application with Gunicorn and uses Render's assigned `PORT`. The dataset is read from the repository's `Data/` directory.

**Free-instance note:** Render's free web services may spin down after a period without traffic. The first request after a spin-down can take some time to respond. Check Render's current plan details before deploying.

## Repository structure

```text
COVID-19-Data-Analysis/
├── .github/
│   └── workflows/
│       └── validate.yml
├── Data/
│   └── covid_19_clean_complete.csv
├── Notebooks/
│   └── covid_19_data_analysis.ipynb
├── scripts/
│   └── check_project.py
├── dashboard.py
├── render.yaml
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting started

### Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DavidAshraf2332/COVID-19-Data-Analysis/blob/main/Notebooks/covid_19_data_analysis.ipynb)

The notebook contains logic to locate the CSV locally or clone this public repository when opened directly in Google Colab.

### Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/DavidAshraf2332/COVID-19-Data-Analysis.git
   cd COVID-19-Data-Analysis
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```bash
   .venv\Scripts\activate
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start Jupyter:

   ```bash
   jupyter notebook
   ```

5. Open `Notebooks/covid_19_data_analysis.ipynb` and run the cells from top to bottom.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data loading, cleaning, aggregation, and analysis |
| NumPy | Numerical operations |
| Matplotlib | Static visualizations |
| Seaborn | Statistical visualization styling |
| Plotly | Interactive visualizations |
| Dash | Interactive web dashboard |
| Jupyter Notebook | Exploratory analysis and documentation |
| Google Colab | Optional cloud notebook environment |

## Interpretation and limitations

- This is historical data ending on 27 July 2020, not a live COVID-19 tracker.
- Confirmed cases, deaths, and recoveries are cumulative measures in the source dataset.
- Monthly new counts are calculated as changes in cumulative reports; reporting revisions may result in negative changes.
- The analysis describes reported data and may reflect differences in testing, reporting practices, and later corrections.
- The project is educational and is not a medical or public-health decision tool.

## Future improvements

- Verify and document the dataset's original publisher, source URL, and license.
- Add automated tests for aggregation and monthly-change calculations.
- Add date-range filters and additional indicators to the dashboard.
- Add selected notebook charts or screenshots to make the results easier to preview.

## Author

**David Ashraf**

- GitHub: [DavidAshraf2332](https://github.com/DavidAshraf2332)
- LinkedIn: [David Ashraf](https://www.linkedin.com/in/david-ashraf-368132252/)
