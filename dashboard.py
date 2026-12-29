from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "Data" / "covid_19_clean_complete.csv"
if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

df = pd.read_csv(DATA_PATH, parse_dates=["Date"])
country_daily = (
    df.groupby(["Country/Region", "Date"], as_index=False)[["Confirmed", "Deaths", "Recovered"]]
      .sum().sort_values(["Country/Region", "Date"])
)
countries = sorted(country_daily["Country/Region"].unique())

app = Dash(__name__)
app.title = "COVID-19 Country Dashboard"
app.layout = html.Div([
    html.H1("COVID-19 Country Trends"),
    html.Label("Select a country/region"),
    dcc.Dropdown(
        id="country",
        options=[{"label": c, "value": c} for c in countries],
        value="Egypt" if "Egypt" in countries else countries[0],
        clearable=False,
    ),
    dcc.Graph(id="confirmed"),
    dcc.Graph(id="deaths"),
    dcc.Graph(id="recovered"),
], style={"maxWidth": "1100px", "margin": "30px auto", "padding": "0 20px"})

@app.callback(
    Output("confirmed", "figure"),
    Output("deaths", "figure"),
    Output("recovered", "figure"),
    Input("country", "value"),
)
def update_charts(country):
    data = country_daily[country_daily["Country/Region"] == country]
    figures = []
    for metric, title in [
        ("Confirmed", "Confirmed cases"),
        ("Deaths", "Deaths"),
        ("Recovered", "Recoveries"),
    ]:
        figures.append(px.line(data, x="Date", y=metric, title=f"{title} — {country}"))
    return figures

if __name__ == "__main__":
    app.run(debug=True, port=8050)
