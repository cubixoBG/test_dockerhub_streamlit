import streamlit as st
from utils.donnees import charger_donnees, traiter_donnees


st.title("Votre chargement de données")

uploaded_file = st.file_uploader("Choisissez un fichier CSV", type=["csv"])
if uploaded_file:
    df = charger_donnees(uploaded_file)
    colonnes_num, colonnes_cat = traiter_donnees(df)
    st.dataframe(df.head())

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Variables numériques")
        st.write(colonnes_num)
        if colonnes_num:
            st.dataframe(df[colonnes_num].describe())
    with col2:
        st.subheader("Variables catégorielles")
        st.write(colonnes_cat)
        if colonnes_cat:
            st.dataframe(df[colonnes_cat].describe())
else:
    st.info("Importez un fichier CSV pour commencer !")
