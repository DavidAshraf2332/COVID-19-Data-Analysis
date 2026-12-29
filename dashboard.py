import os
from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "Data" / "covid_19_clean_complete.csv"

if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

df = pd.read_csv(DATA_PATH, parse_dates=["Date"])

# UPDATE: aggregate province/state records into one daily record per country.
country_daily = (
    df.groupby(["Country/Region", "Date"], as_index=False)[
        ["Confirmed", "Deaths", "Recovered"]
    ]
    .sum()
    .sort_values(["Country/Region", "Date"])
)

countries = sorted(country_daily["Country/Region"].dropna().unique())
if not countries:
    raise ValueError("The dataset does not contain any country records.")

default_country = "Afghanistan" if "Afghanistan" in countries else countries[0]

app = Dash(__name__)
server = app.server
app.title = "COVID-19 Country Dashboard"

app.layout = html.Div(
    [
        html.H1("COVID-19 Country Trends"),
        html.P(
            "Historical cumulative reports from 22 January to 27 July 2020. "
            "Select a country to explore its reported trends."
        ),
        html.Label("Select a country/region"),
        dcc.Dropdown(
            id="country-dropdown",
            options=[{"label": country, "value": country} for country in countries],
            value=default_country,
            placeholder="Select a country",
            clearable=False,
        ),
        dcc.Graph(id="confirmed-cases"),
        dcc.Graph(id="deaths-cases"),
        dcc.Graph(id="recovered-cases"),
    ],
    style={"maxWidth": "1100px", "margin": "30px auto", "padding": "0 20px"},
)


@app.callback(
    Output("confirmed-cases", "figure"),
    Output("deaths-cases", "figure"),
    Output("recovered-cases", "figure"),
    Input("country-dropdown", "value"),
)
def update_graphs(selected_country):
    if selected_country not in countries:
        return {}, {}, {}

    country_data = country_daily[
        country_daily["Country/Region"] == selected_country
    ].sort_values("Date")

    chart_specs = [
        ("Confirmed", "Cumulative confirmed cases"),
        ("Deaths", "Cumulative reported deaths"),
        ("Recovered", "Cumulative reported recoveries"),
    ]

    figures = []
    for metric, axis_title in chart_specs:
        figure = px.line(
            country_data,
            x="Date",
            y=metric,
            labels={metric: axis_title, "Date": "Reporting date"},
            title=f"{axis_title} — {selected_country}",
        )
        figure.update_layout(hovermode="x unified")
        figures.append(figure)

    return tuple(figures)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8060)),
        debug=False,
    )
