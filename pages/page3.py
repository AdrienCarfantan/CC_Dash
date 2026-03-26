import dash
import dash_bootstrap_components as dbc
from dash import html, dcc

dash.register_page(__name__, path="/aide", name="Aide en ligne", order=2)

def lire_markdown(fichier):
    """Lit un fichier Markdown et retourne son contenu."""
    try:
        with open(f"datas/{fichier}", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"*Fichier {fichier} introuvable.*"



layout = dbc.Container([

    dbc.Card([
        dbc.CardHeader(
            html.H5("📚 Présentation de Dash", className="mb-0 text-white")
        ),
        dbc.CardBody([
            dbc.Tabs([
                dbc.Tab(
                    label="Accueil",
                    tab_id="tab-accueil",
                    children=[
                        dbc.Card(
                            dbc.CardBody([
                                dcc.Markdown(
                                    """
## Bienvenue dans l'application Avocado Dashboard

Cette application a été développée dans le cadre du cours **Dash** de l'Université de Tours (M1 MECEN).


                                    """,
                                    className="pt-3"
                                )
                            ])
                        )
                    ]
                ),
                dbc.Tab(
                    label="Layout",
                    tab_id="tab-layout",
                    children=[
                        dbc.Card(
                            dbc.CardBody([
                                dcc.Markdown(
                                    lire_markdown("expli1.md"),
                                    className="pt-3"
                                )
                            ])
                        )
                    ]
                ),
                dbc.Tab(
                    label="CallBack",
                    tab_id="tab-callback",
                    children=[
                        dbc.Card(
                            dbc.CardBody([
                                dcc.Markdown(
                                    lire_markdown("expli2.md"),
                                    className="pt-3"
                                )
                            ])
                        )
                    ]
                ),
                dbc.Tab(
                    label="Multipages",
                    tab_id="tab-multipages",
                    children=[
                        dbc.Card(
                            dbc.CardBody([
                                dcc.Markdown(
                                    lire_markdown("expli3.md"),
                                    className="pt-3"
                                )
                            ])
                        )
                    ]
                ),
            ],
            id="tabs-page3",
            active_tab="tab-accueil",
            )
        ])
    ], className="mb-4")

], fluid=True)