import pandas as pd
import streamlit as st

st.title("Mise en cache du chargement de données")


@st.cache_data
def charger_donnees(my_file):
    return pd.read_csv(my_file)


# Sélection du fichier
uploaded_file = st.file_uploader("Importer un fichier CSV", type=["csv"])


@st.cache_data
def traiter_donnees(df):
    # Colonne °F juste après la colonne °C
    df.insert(df.columns.get_loc("T_degC") + 1, "T_degF", df["T_degC"] * 9 / 5 + 32)
    return df


if uploaded_file:
    df = charger_donnees(uploaded_file)
    if "T_degC" not in df.columns:
        st.error("Le fichier doit contenir une colonne T_degC.")
        st.stop()
    df_clean = traiter_donnees(df)
    st.success("Données chargées et traitées !")
    st.dataframe(df_clean.head())
