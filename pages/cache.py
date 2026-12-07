import streamlit as st
import pandas as pd

st.title("Mise en cache du chargement de données")

@st.cache_data
def charger_donnees(my_file):
    return pd.read_csv(my_file)

# Sélection du fichier
uploaded_file = st.file_uploader("Importer un fichier CSV", type=["csv"])

@st.cache_data
def traiter_donnees(df):
    df.insert(6, "T_degF", 0)
    df["T_degF"] = (df["T_degC"] * 9 / 5) + 32
    return df

# ...
if uploaded_file:
    df = charger_donnees(uploaded_file)
    df_clean = traiter_donnees(df)
    st.success("Données chargées et traitées !")
    st.dataframe(df_clean.head())