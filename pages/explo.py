import pandas as pd
import streamlit as st

st.title("Exploration de données")
uploaded_file = st.file_uploader("Importer un fichier CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Aperçu des données")
    st.dataframe(df)
    # Colonnes disponibles
    colonnes = list(df.columns)
    # Sélection dynamique de colonnes à afficher
    colonnes_selection = st.multiselect("Colonnes à afficher :", colonnes, default=colonnes[:3])
    st.dataframe(df[colonnes_selection])
