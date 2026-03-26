from dash import Input, Output, callback
import pandas as pd
import plotly.express as px

df = pd.read_csv("datas/avocado.csv")


@callback(
    Output("graph-region-selectionnee", "figure"),
    Input("select-region-page1", "value")
)
def update_graph_region(region_selectionnee):
    df_region = df[df["region"] == region_selectionnee].sort_values("Date")

    fig = px.line(
        df_region,
        x="Date",
        y="Total Volume",
        title=f"Quantités vendues - {region_selectionnee}",
        labels={"Total Volume": "Volume total", "Date": "Date"}
    )
    fig.update_layout(
        margin=dict(l=10, r=10, t=40, b=10),
        hovermode="x unified",
        showlegend=False
    )

    return fig