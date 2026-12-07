from pathlib import Path

import pytest
import streamlit as st
from streamlit.testing.v1 import AppTest

RACINE = Path(__file__).resolve().parent.parent

# Extrait façon CalCOFI : colonnes attendues par les pages (T_degC, Depthm, Sta_ID...)
CALCOFI = b"""Cst_Cnt,Btl_Cnt,Sta_ID,Depth_ID,Depthm,T_degC,Salnty,O2ml_L,STheta,ChlorA
1,1,054.0 056.0,A1,0,10.5,33.44,6.1,25.6,0.1
1,2,054.0 056.0,A2,8,10.46,33.44,6.0,25.65,0.2
1,3,054.0 056.0,A3,10,10.46,33.437,5.9,25.65,0.3
2,4,060.0 080.0,B1,0,12.1,33.5,5.8,25.1,0.4
2,5,060.0 080.0,B2,20,11.0,33.6,5.5,25.3,0.5
3,6,070.0 090.0,C1,50,9.2,33.9,4.9,26.0,
"""

# Colonnes sans rapport avec CalCOFI : teste les valeurs par défaut de repli
GENERIQUE = b"""ville,a,b,c
Paris,1,2.5,3
Lyon,4,5.5,6
Paris,7,8.5,9
"""

NUMERIQUE = b"""a,b
1,2
3,4
"""

TEXTE = b"""nom,ville
Alice,Paris
Bob,Lyon
"""


@pytest.fixture(autouse=True)
def vider_cache():
    st.cache_data.clear()


@pytest.fixture
def lancer():
    """Lance une page, importe éventuellement un CSV, et renvoie l'AppTest."""

    def _lancer(page, contenu=None):
        at = AppTest.from_file(str(RACINE / page), default_timeout=30)
        at.run()
        if contenu is not None:
            at.file_uploader[0].set_value(("data.csv", contenu, "text/csv"))
            at.run()
        assert not at.exception, at.exception
        return at

    return _lancer
