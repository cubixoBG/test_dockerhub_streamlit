import streamlit as st
import pandas as pd


@st.cache_data
def charger_donnees(fichier):
    return pd.read_csv(fichier)


@st.cache_data
def traiter_donnees(df):
    colonnes_num = df.select_dtypes(include="number").columns.tolist()
    colonnes_cat = df.select_dtypes(exclude="number").columns.tolist()
    return colonnes_num, colonnes_cat
