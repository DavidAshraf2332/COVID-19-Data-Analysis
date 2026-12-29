from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "covid_19_clean_complete.csv"
if not DATA.exists():
    DATA = ROOT / "covid_19_clean_complete.csv"
if not DATA.exists():
    raise FileNotFoundError("Dataset missing. Run python scripts/download_data.py")

raw = pd.read_csv(DATA, parse_dates=["Date"])
daily = (raw.groupby(["Country/Region", "Date", "WHO Region"], as_index=False)
         .agg(Confirmed=("Confirmed", "sum"), Deaths=("Deaths", "sum"),
              Recovered=("Recovered", "sum"), Active=("Active", "sum")))
daily = daily.sort_values(["Country/Region", "Date"])
for metric in ["Confirmed", "Deaths", "Recovered"]:
    daily[f"New {metric}"] = daily.groupby("Country/Region")[metric].diff().fillna(0)

countries = sorted(daily["Country/Region"].dropna().unique())
app = Dash(__name__)
app.title = "COVID-19 Data Dashboard"
app.layout = html.Div([
    html.H1("COVID-19 Global Trends Dashboard"),
    html.P("Historical data through 27 July 2020. Cumulative totals and daily reported changes are separate."),
    html.Label("Select a country"),
    dcc.Dropdown([{"label": c, "value": c} for c in countries],
                 value=countries[0] if countries else None, id="country"),
    dcc.Graph(id="confirmed"), dcc.Graph(id="deaths"),
    dcc.Graph(id="recovered"), dcc.Graph(id="daily-new")
], style={"maxWidth": "1100px", "margin": "auto", "padding": "24px"})

@app.callback(Output("confirmed", "figure"), Output("deaths", "figure"),
              Output("recovered", "figure"), Output("daily-new", "figure"),
              Input("country", "value"))
def update(country):
    d = daily[daily["Country/Region"] == country]
    def line(y, title):
        return px.line(d, x="Date", y=y, title=title)
    changes = d.melt(id_vars=["Date"],
                     value_vars=["New Confirmed", "New Deaths", "New Recovered"],
                     var_name="Metric", value_name="Daily change")
    fig = px.line(changes, x="Date", y="Daily change", color="Metric",
                  title="Daily reported changes (negative revisions retained)")
    return (line("Confirmed", "Cumulative confirmed cases"),
            line("Deaths", "Cumulative deaths"),
            line("Recovered", "Cumulative recoveries"), fig)

if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=8050)
