from tests.conftest import CALCOFI


def test_sans_fichier_rien_n_est_affiche(lancer):
    at = lancer("pages/explo.py")
    assert at.title[0].value == "Exploration de données"
    assert len(at.dataframe) == 0


def test_affiche_les_trois_premieres_colonnes_par_defaut(lancer):
    at = lancer("pages/explo.py", CALCOFI)
    assert len(at.dataframe[0].value.columns) == 10
    assert at.multiselect[0].value == ["Cst_Cnt", "Btl_Cnt", "Sta_ID"]
    assert list(at.dataframe[1].value.columns) == ["Cst_Cnt", "Btl_Cnt", "Sta_ID"]


def test_choix_des_colonnes(lancer):
    at = lancer("pages/explo.py", CALCOFI)
    at.multiselect[0].set_value(["T_degC", "Salnty"]).run()
    assert list(at.dataframe[1].value.columns) == ["T_degC", "Salnty"]
