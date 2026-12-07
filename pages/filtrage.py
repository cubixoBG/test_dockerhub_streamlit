import streamlit as st
import pandas as pd


st.title("Filtrage et transformations de données")

uploaded_file = st.file_uploader("Importer un fichier CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    # Sélection d'une colonne catégorielle (autres que numérique)
    colonnes_catego = df.select_dtypes(include="object").columns.tolist()
if colonnes_catego:
    col_filtre = st.selectbox("Choisir une colonne à filtrer :", colonnes_catego)
    valeurs_uniques = df[col_filtre].dropna().unique().tolist()
    valeurs_filtrees = st.multiselect(f"Filtrer les valeurs de {col_filtre} :", valeurs_uniques, default=valeurs_uniques[:2])
    df = df[df[col_filtre].isin(valeurs_filtrees)]

st.subheader("Données filtrées")
st.dataframe(df) 

# Transformation : agrégation sur une colonne numérique
colonnes_num = df.select_dtypes(include=["float64", "int64"]).columns.tolist()

if len(colonnes_num) > 1:
    col_groupe = st.selectbox("Grouper par :", colonnes_catego)
    col_valeur = st.selectbox("Colonne à agréger :", colonnes_num)
    df_grouped = df.groupby(col_groupe)[col_valeur].mean().reset_index()
    st.bar_chart(df_grouped, x=col_groupe, y=col_valeur)