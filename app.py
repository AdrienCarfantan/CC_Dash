import dash
import dash_bootstrap_components as dbc
from dash import html

import pages.page1_cb
import pages.page2_cb

app = dash.Dash(
    __name__,
    use_pages=True,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True,
    title="Avocado Dashboard"
)

server = app.server


navbar = dbc.Navbar(
    dbc.Container([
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