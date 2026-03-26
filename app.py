import dash
from dash import html, dcc

app = dash.Dash(__name__, use_pages=True)

def navbar():
    return html.Div([
        dcc.Link(page["name"], href=page["path"], style={"margin": "10px"})
        for page in dash.page_registry.values()
    ])

app.layout = html.Div([
    navbar(),
    dash.page_container
])

if __name__ == "__main__":
    app.run(debug=True)