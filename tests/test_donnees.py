import io

from tests.conftest import CALCOFI, TEXTE
from utils.donnees import charger_donnees, traiter_donnees


def test_charger_donnees_lit_le_csv():
    df = charger_donnees(io.BytesIO(CALCOFI))
    assert df.shape == (6, 10)
    assert df["T_degC"].iloc[0] == 10.5


def test_traiter_donnees_separe_num_et_cat():
    df = charger_donnees(io.BytesIO(CALCOFI))
    num, cat = traiter_donnees(df)
    assert num == ["Cst_Cnt", "Btl_Cnt", "Depthm", "T_degC", "Salnty", "O2ml_L", "STheta", "ChlorA"]
    assert cat == ["Sta_ID", "Depth_ID"]


def test_traiter_donnees_sans_numerique():
    num, cat = traiter_donnees(charger_donnees(io.BytesIO(TEXTE)))
    assert num == []
    assert cat == ["nom", "ville"]
