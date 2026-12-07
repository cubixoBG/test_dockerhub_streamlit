from tests.conftest import CALCOFI, NUMERIQUE, TEXTE


def test_sans_fichier_affiche_une_aide(lancer):
    at = lancer("app.py")
    assert at.title[0].value == "Votre chargement de données"
    assert "Importez un fichier CSV" in at.info[0].value
    assert len(at.dataframe) == 0


def test_avec_calcofi_affiche_apercu_et_statistiques(lancer):
    at = lancer("app.py", CALCOFI)
    assert not at.info
    # aperçu + describe numérique + describe catégoriel
    assert len(at.dataframe) == 3
    assert len(at.dataframe[0].value) == 5
    assert [s.value for s in at.subheader] == ["Variables numériques", "Variables catégorielles"]
    assert list(at.dataframe[2].value.columns) == ["Sta_ID", "Depth_ID"]


def test_sans_colonne_categorielle(lancer):
    at = lancer("app.py", NUMERIQUE)
    assert len(at.dataframe) == 2  # aperçu + describe numérique


def test_sans_colonne_numerique(lancer):
    at = lancer("app.py", TEXTE)
    assert len(at.dataframe) == 2  # aperçu + describe catégoriel
    assert list(at.dataframe[1].value.columns) == ["nom", "ville"]
