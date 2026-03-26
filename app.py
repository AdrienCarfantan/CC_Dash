"""
Application Dash principale - Avocado Dashboard
Point d'entrée de l'application multipages (Commit 6)

Installation :
    uv pip install dash dash-bootstrap-components pandas plotly

Lancement :
    python app.py
"""

import dash
import dash_bootstrap_components as dbc
from dash import html

# Import des callbacks de chaque page
# (nécessaire pour que les callbacks soient enregistrés au démarrage)
import pages.page1_cb  # noqa: F401

# Initialisation de l'application avec le thème Bootstrap
app = dash.Dash(
    __name__,
    use_pages=True,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True,
    title="Avocado Dashboard"
)

server = app.server

# ─── BARRE DE NAVIGATION ──────────────────────────────────────────────────────

navbar = dbc.Navbar(
    dbc.Container([
        # Brand / logo
        dbc.NavbarBrand(
            "Application des M1 MECEN",
            style={"fontWeight": "700", "fontSize": "1.1rem", "letterSpacing": "0.03em"}
        ),
        # Bouton toggle pour mobile
        dbc.NavbarToggler(id="navbar-toggler"),
        # Liens de navigation générés dynamiquement depuis le registre de pages
        dbc.Collapse(
            dbc.Nav([
                dbc.NavLink(
                    page["name"],
                    href=page["path"],
                    active="exact",
                    className="nav-link-custom"
                )
                for page in dash.page_registry.values()
            ], navbar=True, pills=True),
            id="navbar-collapse",
            navbar=True
        )
    ], fluid=True),
    className="mb-4 shadow-sm"
)


# ─── LAYOUT PRINCIPAL ─────────────────────────────────────────────────────────

app.layout = html.Div([
    navbar,
    dbc.Container(
        dash.page_container,
        fluid=True,
        className="px-4"
    )
])


if __name__ == "__main__":
    app.run(debug=True)