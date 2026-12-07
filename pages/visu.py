import streamlit as st
import plotly.express as px
from utils.donnees import charger_donnees, traiter_donnees

st.title("Visualisations du dataset CalCOFI")

uploaded_file = st.file_uploader("Importer le fichier bottle.csv (CalCOFI)", type=["csv"])
if not uploaded_file:
    st.info("Importez un fichier CSV pour commencer !")
    st.stop()

df = charger_donnees(uploaded_file)
colonnes_num, colonnes_cat = traiter_donnees(df)


def choix(label, nom_calcofi, cle):
    """Selectbox sur les colonnes numériques, pré-réglée sur la colonne CalCOFI si elle existe."""
    index = colonnes_num.index(nom_calcofi) if nom_calcofi in colonnes_num else 0
    return st.selectbox(label, colonnes_num, index=index, key=cle)

echantillon = df.sample(min(5000, len(df)), random_state=0)

onglets = st.tabs(["Distribution", "Profil vertical", "Diagramme T-S", "Corrélations", "Stations"])

with onglets[0]:
    st.caption("Répartition des valeurs d'une variable (température, salinité, oxygène...).")
    var = choix("Variable", "T_degC", "hist")
    st.plotly_chart(px.histogram(df, x=var, nbins=60))

with onglets[1]:
    st.caption("Évolution d'une variable avec la profondeur : la surface est en haut.")
    var = choix("Variable", "T_degC", "profil_x")
    prof = choix("Profondeur", "Depthm", "profil_y")
    fig = px.scatter(echantillon, x=var, y=prof, opacity=0.3)
    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig)

with onglets[2]:
    st.caption("Diagramme température-salinité, classique en océanographie pour identifier les masses d'eau.")
    x = choix("Axe X", "Salnty", "ts_x")
    y = choix("Axe Y", "T_degC", "ts_y")
    couleur = choix("Couleur", "Depthm", "ts_c")
    st.plotly_chart(px.scatter(echantillon, x=x, y=y, color=couleur, opacity=0.5,
                               color_continuous_scale="Viridis"))

with onglets[3]:
    st.caption("Corrélations entre variables numériques (1 = liées, -1 = opposées).")
    par_defaut = [c for c in ["Depthm", "T_degC", "Salnty", "O2ml_L", "STheta", "ChlorA"] if c in colonnes_num]
    choisies = st.multiselect("Variables", colonnes_num, default=par_defaut or colonnes_num[:5])
    if len(choisies) > 1:
        st.plotly_chart(px.imshow(df[choisies].corr(), text_auto=".2f", zmin=-1, zmax=1,
                                  color_continuous_scale="RdBu_r"))

with onglets[4]:
    st.caption("Nombre de mesures par modalité d'une variable catégorielle.")
    if colonnes_cat:
        index = colonnes_cat.index("Sta_ID") if "Sta_ID" in colonnes_cat else 0
        cat = st.selectbox("Variable catégorielle", colonnes_cat, index=index)
        comptes = df[cat].value_counts().head(20).reset_index()
        st.plotly_chart(px.bar(comptes, x=cat, y="count"))
    else:
        st.info("Aucune variable catégorielle dans ce fichier.")
