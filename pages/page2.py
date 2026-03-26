"""
Page 2 - Affichage des données dans un tableau
Layout de la page 2 (Commit 3)
"""

import dash
import dash_bootstrap_components as dbc
from dash import html, dcc, dash_table
import pandas as pd

dash.register_page(__name__, path="/donnees", name="Affichage des données", order=1)

# Chargement des données
df = pd.read_csv("datas/avocado.csv")

# Colonnes à exclure
COLONNES_EXCLUES = ["Unnamed: 0", "4046", "4225", "4770", "Small Bags", "Large Bags", "XLarge Bags"]

# Colonnes à afficher
COLONNES_AFFICHEES = [col for col in df.columns if col not in COLONNES_EXCLUES]

# Régions et types sans doublon
all_regions = sorted(df["region"].unique())
all_types = sorted(df["type"].unique())

# Options radio pour le type
radio_options = [{"label": " Tous", "value": "Tous"}] + [
    {"label": f" {t}", "value": t} for t in all_types
]


# ─── LAYOUT ───────────────────────────────────────────────────────────────────

layout = dbc.Container([

    dbc.Row([

        # Menu déroulant région
        dbc.Col([
            html.Div("Sélectionner une région :", className="select-label"),
            dcc.Dropdown(
                id="select-region-page2",
                options=[{"label": r, "value": r} for r in all_regions],
                value=all_regions[0],
                clearable=False,
                style={"borderRadius": "8px"}
            )
        ], md=5, xs=12, className="mb-3"),

        # Radio type d'avocat
        dbc.Col([
            html.Div("Sélectionner un type :", className="select-label"),
            dbc.RadioItems(
                id="radio-type-page2",
                options=radio_options,
                value="Tous",
                inline=True,
                className="mt-1"
            )
        ], md=5, xs=12, className="mb-3"),

        # Badge nombre de lignes
        dbc.Col([
            html.Div(className="d-flex align-items-end h-100 justify-content-end pb-1", children=[
                dbc.Badge(
                    id="badge-nb-lignes",
                    color="primary",
                    className="badge-lignes",
                    style={"fontSize": "0.9rem"}
                )
            ])
        ], md=2, xs=12, className="mb-3"),

    ], className="align-items-end mb-3 p-3 row-filtres rounded"),

    # Tableau de données
    dbc.Row([
        dbc.Col([
            dash_table.DataTable(
                id="tableau-donnees",
                columns=[{"name": col, "id": col} for col in COLONNES_AFFICHEES],
                data=[],
                sort_action="native",
                sort_mode="single",
                page_action="native",
                page_size=15,
                style_table={"overflowX": "auto", "borderRadius": "8px", "backgroundColor": "#111c2d"},
                style_header={
                    "backgroundColor": "#1565c0",
                    "color": "white",
                    "fontWeight": "bold",
                    "textAlign": "center",
                    "border": "none",
                    "padding": "10px"
                },
                style_cell={
                    "textAlign": "center",
                    "padding": "8px 12px",
                    "border": "1px solid #1e3a5f",
                    "fontSize": "0.85rem",
                    "fontFamily": "Segoe UI, sans-serif",
                    "backgroundColor": "#111c2d",
                    "color": "#d0dce8"
                },
                style_data_conditional=[
                    {
                        "if": {"row_index": "odd"},
                        "backgroundColor": "#0d1b2a"
                    },
                    {
                        "if": {"state": "active"},
                        "backgroundColor": "#1a2d45",
                        "border": "1px solid #1565c0"
                    }
                ],
                style_header_conditional=[
                    {
                        "if": {"column_id": col},
                        "textAlign": "center"
                    }
                    for col in COLONNES_AFFICHEES
                ]
            )
        ])
    ])

], fluid=True)