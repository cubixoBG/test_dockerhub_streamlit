from tests.conftest import CALCOFI, GENERIQUE, NUMERIQUE


def test_sans_fichier_affiche_une_aide(lancer):
    at = lancer("pages/visu.py")
    assert "Importez un fichier CSV" in at.info[0].value
    assert len(at.tabs) == 0


def test_cinq_onglets_et_graphiques(lancer):
    at = lancer("pages/visu.py", CALCOFI)
    assert [t.label for t in at.tabs] == ["Distribution", "Profil vertical", "Diagramme T-S", "Corrélations", "Stations"]
    assert len(at.get("plotly_chart")) == 5


def test_colonnes_calcofi_preselectionnees(lancer):
    at = lancer("pages/visu.py", CALCOFI)
    assert at.selectbox(key="hist").value == "T_degC"
    assert at.selectbox(key="profil_y").value == "Depthm"
    assert at.selectbox(key="ts_x").value == "Salnty"
    assert at.multiselect[0].value == ["Depthm", "T_degC", "Salnty", "O2ml_L", "STheta", "ChlorA"]
    assert at.selectbox[-1].value == "Sta_ID"


def test_correlation_demande_deux_variables(lancer):
    at = lancer("pages/visu.py", CALCOFI)
    at.multiselect[0].set_value(["T_degC"]).run()
    assert len(at.get("plotly_chart")) == 4


def test_fichier_generique_utilise_les_valeurs_de_repli(lancer):
    at = lancer("pages/visu.py", GENERIQUE)
    assert at.selectbox(key="hist").value == "a"
    assert at.multiselect[0].value == ["a", "b", "c"]
    assert at.selectbox[-1].value == "ville"
    assert len(at.get("plotly_chart")) == 5


def test_sans_colonne_categorielle(lancer):
    at = lancer("pages/visu.py", NUMERIQUE)
    assert "Aucune variable catégorielle" in at.info[0].value
    assert len(at.get("plotly_chart")) == 4
