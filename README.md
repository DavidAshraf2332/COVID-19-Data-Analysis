# COVID-19 Data Analysis

Exploratory analysis of the COVID-19 Clean Complete dataset (22 January 2020 – 27 July 2020), using Python, Pandas, Matplotlib, Seaborn and Plotly. The project also includes a separate interactive Dash dashboard.

## Open in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DavidAshraf2332/COVID-19-Data-Analysis/blob/main/Notebooks/covid_19_data_analysis.ipynb)

The notebook checks for the CSV locally. If opened directly from GitHub in Google Colab, it clones this public repository and reads `Data/covid_19_clean_complete.csv` automatically. Keep the repository public for this one-click workflow.

## Project structure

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

## Run the notebook locally

1. Download or clone this repository.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
3. Open the notebook:

   ```bash
   jupyter notebook
   ```
4. Open `Notebooks/covid_19_data_analysis.ipynb` and run all cells.

## Run the interactive dashboard

Run this separately from the project root:

```bash
python dashboard.py
```

Then open `http://127.0.0.1:8060` in your browser. The dashboard aggregates province/state rows into one daily total per country before plotting the selected country.

## Notes and limitations

- The dataset is historical and ends on 27 July 2020; it is not a source for current health information or medical advice.
- The notebook retains the original analysis steps. In particular, the monthly deaths chart preserves the original sum of daily cumulative death counts; it should not be interpreted as monthly new deaths.
- The WHO-region and Europe pie charts describe record counts in the dataset, not the share of total deaths.
- The data contains reporting limitations and historical revisions. Negative `Active` values may appear in the source data.

## Author

David Ashraf  
GitHub: [DavidAshraf2332](https://github.com/DavidAshraf2332)  
LinkedIn: [David Ashraf](https://www.linkedin.com/in/david-ashraf-368132252/)
