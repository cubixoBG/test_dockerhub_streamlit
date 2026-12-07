from tests.conftest import CALCOFI, NUMERIQUE, TEXTE


def test_sans_fichier_affiche_une_aide(lancer):
    at = lancer("pages/filtrage.py")
    assert "Importez un fichier CSV" in at.info[0].value
    assert len(at.dataframe) == 0


def test_filtre_par_defaut_sur_deux_valeurs(lancer):
    at = lancer("pages/filtrage.py", CALCOFI)
    assert at.selectbox[0].value == "Sta_ID"
    assert at.multiselect[0].value == ["054.0 056.0", "060.0 080.0"]
    assert len(at.dataframe[0].value) == 5


def test_changer_le_filtre(lancer):
    at = lancer("pages/filtrage.py", CALCOFI)
    at.multiselect[0].set_value(["070.0 090.0"]).run()
    assert at.dataframe[0].value["Sta_ID"].tolist() == ["070.0 090.0"]


def test_moyenne_par_groupe(lancer):
    at = lancer("pages/filtrage.py", CALCOFI)
    at.selectbox[2].set_value("T_degC").run()
    assert len(at.get("vega_lite_chart")) == 1


def test_sans_colonne_categorielle_pas_de_filtre(lancer):
    at = lancer("pages/filtrage.py", NUMERIQUE)
    assert len(at.selectbox) == 0
    assert len(at.dataframe[0].value) == 2


def test_sans_colonne_numerique_pas_de_graphique(lancer):
    at = lancer("pages/filtrage.py", TEXTE)
    assert len(at.selectbox) == 1  # seulement le filtre
    assert len(at.get("vega_lite_chart")) == 0
