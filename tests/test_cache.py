import pytest

from tests.conftest import CALCOFI, NUMERIQUE


def test_sans_fichier_rien_n_est_affiche(lancer):
    at = lancer("pages/cache.py")
    assert len(at.dataframe) == 0
    assert not at.success


def test_ajoute_la_temperature_en_fahrenheit(lancer):
    at = lancer("pages/cache.py", CALCOFI)
    assert at.success[0].value == "Données chargées et traitées !"
    df = at.dataframe[0].value
    colonnes = list(df.columns)
    assert colonnes[colonnes.index("T_degC") + 1] == "T_degF"
    assert df["T_degF"].iloc[0] == pytest.approx(50.9)


def test_sans_colonne_temperature(lancer):
    at = lancer("pages/cache.py", NUMERIQUE)
    assert "T_degC" in at.error[0].value
    assert len(at.dataframe) == 0
