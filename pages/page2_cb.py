from dash import Input, Output, callback
import pandas as pd

# Chargement des données
df = pd.read_csv("datas/avocado.csv")

# Colonnes à exclure
COLONNES_EXCLUES = ["Unnamed: 0", "4046", "4225", "4770", "Small Bags", "Large Bags", "XLarge Bags"]
COLONNES_AFFICHEES = [col for col in df.columns if col not in COLONNES_EXCLUES]


@callback(
    Output("tableau-donnees", "data"),
    Output("badge-nb-lignes", "children"),
    Input("select-region-page2", "value"),
    Input("radio-type-page2", "value")
)
def update_tableau(region, type_avocat):
    df_filtered = df[df["region"] == region].copy()

    if type_avocat != "Tous":
        df_filtered = df_filtered[df_filtered["type"] == type_avocat]

    df_display = df_filtered[COLONNES_AFFICHEES]
    nb_lignes = len(df_display)
    badge_text = f"Lignes : {nb_lignes}"

    return df_display.to_dict("records"), badge_text