import streamlit as st

from utils.donnees import charger_donnees, traiter_donnees

st.title("Filtrage et transformations de données")

uploaded_file = st.file_uploader("Importer un fichier CSV", type=["csv"])
if not uploaded_file:
    st.info("Importez un fichier CSV pour commencer !")
    st.stop()

df = charger_donnees(uploaded_file)
colonnes_num, colonnes_cat = traiter_donnees(df)

# Filtre sur une colonne catégorielle
if colonnes_cat:
    col_filtre = st.selectbox("Choisir une colonne à filtrer :", colonnes_cat)
    valeurs_uniques = df[col_filtre].dropna().unique().tolist()
    valeurs_filtrees = st.multiselect(f"Filtrer les valeurs de {col_filtre} :", valeurs_uniques, default=valeurs_uniques[:2])
    df = df[df[col_filtre].isin(valeurs_filtrees)]

st.subheader("Données filtrées")
st.dataframe(df)

# Transformation : moyenne d'une colonne numérique par groupe
if colonnes_cat and colonnes_num:
    col_groupe = st.selectbox("Grouper par :", colonnes_cat)
    col_valeur = st.selectbox("Colonne à agréger :", colonnes_num)
    df_grouped = df.groupby(col_groupe)[col_valeur].mean().reset_index()
    st.bar_chart(df_grouped, x=col_groupe, y=col_valeur)
