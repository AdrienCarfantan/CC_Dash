import dash
from dash import html, dcc
import pandas as pd

dash.register_page(__name__, path="/", name="Page 1")

df = pd.read_csv("datas/avocado.csv")

regions = ["MidSouth", "Northeast", "SouthCentral", "Southeast", "TotalUS", "West"]

layout = html.Div([
    html.H2("Comparaison des ventes d'avocats"),

    html.Div([
        # Graphique 1
        html.Div([
            dcc.Graph(id="graph-total")
        ], style={"width": "50%", "display": "inline-block"}),

        # Graphique 2 + filtres
        html.Div([
            html.Div("Choisir une région :", style={"fontWeight": "bold"}),

            dcc.Dropdown(
                id="region-dropdown",
                options=[{"label": r, "value": r} for r in df["region"].unique()],
                value="TotalUS"
            ),

            dcc.Graph(id="graph-region")
        ], style={"width": "50%", "display": "inline-block"})
    ])
])