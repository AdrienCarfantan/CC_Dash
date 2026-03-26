import dash
import dash_bootstrap_components as dbc
from dash import html, dcc
import pandas as pd
import plotly.express as px

dash.register_page(__name__, path="/", name="Comparaison régions", order=0)

df = pd.read_csv("datas/avocado.csv")

REGIONS_PRINCIPALES = ["MidSouth", "Northeast", "SouthCentral", "Southeast", "TotalUS", "West"]

all_regions = sorted(df["region"].unique())

df_main = df[df["region"].isin(REGIONS_PRINCIPALES)].copy()
df_main = df_main.sort_values("Date")

fig_main = px.line(
    df_main,
    x="Date",
    y="Total Volume",
    color="region",
    title="Quantités vendues - Régions principales",
    labels={"Total Volume": "Volume total", "Date": "Date", "region": "Région"},
    color_discrete_sequence=px.colors.qualitative.Set2
)


# ─── LAYOUT ───────────────────────────────────────────────────────────────────

layout = dbc.Container([

    dbc.Card([
        dbc.CardHeader(
            html.H5("Quantités vendues (Total Volume)", className="mb-0")
        ),
        dbc.CardBody([
            dbc.Row([

                dbc.Col([
                    dcc.Graph(
                        id="graph-regions-principales",
                        figure=fig_main,
                        style={"height": "450px"}
                    )
                ], md=6),

                dbc.Col([
                    dbc.Badge(
                        "Sélectionnez une région :",
                        color="primary",
                        className="mb-2 w-100 text-center p-2"
                    ),
                    dcc.Dropdown(
                        id="select-region-page1",
                        options=[{"label": r, "value": r} for r in all_regions],
                        value=all_regions[0],
                        clearable=False,
                        className="mb-3"
                    ),
                    dcc.Graph(
                        id="graph-region-selectionnee",
                        style={"height": "350px"}
                    )
                ], md=6)

            ])
        ])
    ], className="mb-4")

], fluid=True)