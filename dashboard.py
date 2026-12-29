from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "Data" / "covid_19_clean_complete.csv"
if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

df = pd.read_csv(DATA_PATH, parse_dates=["Date"])
# Combine province/state rows so each country has one daily total, as the dropdown implies.
country_daily = (
    df.groupby(["Country/Region", "Date"], as_index=False)[["Confirmed", "Deaths", "Recovered"]]
      .sum()
      .sort_values(["Country/Region", "Date"])
)
countries = sorted(country_daily["Country/Region"].dropna().unique())

app = Dash(__name__)
app.title = "COVID-19 Country Dashboard"
app.layout = html.Div([
    html.H1("COVID-19 Country Trends"),
    html.Label("Select a country/region"),
    dcc.Dropdown(
        id="country-dropdown",
        options=[{"label": country, "value": country} for country in countries],
        value="Afghanistan" if "Afghanistan" in countries else countries[0],
        placeholder="Select a country",
        clearable=False,
    ),
    dcc.Graph(id="confirmed-cases"),
    dcc.Graph(id="deaths-cases"),
    dcc.Graph(id="recovered-cases"),
], style={"maxWidth": "1100px", "margin": "30px auto", "padding": "0 20px"})

@app.callback(
    Output("confirmed-cases", "figure"),
    Output("deaths-cases", "figure"),
    Output("recovered-cases", "figure"),
    Input("country-dropdown", "value"),
)
def update_graphs(selected_country):
    if not selected_country:
        return {}, {}, {}
    country_data = country_daily[country_daily["Country/Region"] == selected_country]
    figures = []
    for metric, title in [
        ("Confirmed", "Confirmed Cases"),
        ("Deaths", "Deaths Cases"),
        ("Recovered", "Recovered Cases"),
    ]:
        figures.append(px.line(
            country_data, x="Date", y=metric,
            labels={metric: title, "Date": "Date"},
            title=f"{title} in {selected_country}",
        ))
    return tuple(figures)

if __name__ == "__main__":
    app.run(debug=False, port=8060)
