"""Controles de las fuentes auxiliares: lectura del informe en PDF del IPC de la Ciudad."""
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ipc_nowcast import fuentes  # noqa: E402

# texto del cuadro C.1 y del de agrupamientos tal como lo extrae pdfplumber (informe 2077, nov-2026)
TEXTO = """C.1 IPCBA según divisiones de la canasta. Índice y variación porcentual respecto del mes anterior,
acumulado anual e interanual. Ciudad de Buenos Aires. Noviembre de 2026
Nivel General 2.738,69 2.695,00 1,6 28,1 31,5
01 Alimentos y bebidas no alcohólicas 17,13% 2.741,04 2.738,99 0,1 25,9 28,9
02 Bebidas alcohólicas y tabaco 1,60% 2.584,36 2.563,54 0,8 20,4 23,2
03 Prendas de vestir y calzado 5,31% 1.531,56 1.550,54 -1,2 5,1 6,4
Vivienda, agua, electricidad,
04 17,43% 3.227,87 3.165,95 2,0 34,2 37,1
gas y otros combustibles
Equipamiento y
05 5,91% 2.161,37 2.070,75 4,4 35,5 37,6
06 Salud 8,70% 2.938,73 2.872,29 2,3 30,6 33,8
07 Transporte 11,44% 2.702,80 2.633,80 2,6 31,0 38,1
08 Información y comunicación 7,32% 2.184,39 2.140,28 2,1 23,8 26,8
09 Recreación y cultura 6,12% 2.341,69 2.329,99 0,5 28,0 27,0
10 Educación 4,73% 2.999,21 2.942,90 1,9 30,2 33,6
11 Restaurantes y hoteles 9,58% 3.157,53 3.116,54 1,3 22,5 27,7
12 Seguros y servicios financieros 0,76% 4.438,15 4.281,31 3,7 30,1 36,0
Cuidado personal, protección
13 3,98% 2.768,42 2.706,67 2,3 29,5 32,1
Estacionales 10,19% 1.750,90 1.830,63 -4,4 14,8 14,2 -0,30
Regulados 18,59% 3.362,83 3.266,61 2,9 37,3 41,8 0,66
Resto IPCBA 71,22% 2.717,15 2.669,52 1,8 26,7 30,3 1,26
"""


def test_leer_informe_ipcba():
    f = fuentes.leer_informe_ipcba(TEXTO, pd.Timestamp("2026-11-01"))
    assert set(f) == set(fuentes.IPCBA)
    assert f["00"] == (2738.69, 2695.00, 1.6)
    assert f["03"] == (1531.56, 1550.54, -1.2)
    assert f["04"][0] == 3227.87
    assert f["12a"][0] == 4438.15 and f["12b"][0] == 2768.42
    assert f["Estacional"] == (1750.90, 1830.63, -4.4)
    for v, va, var in f.values():
        assert abs(round((v / va - 1) * 100, 1) - var) <= 0.11


def test_leer_informe_ipcba_otro_mes():
    with pytest.raises(ValueError):
        fuentes.leer_informe_ipcba(TEXTO, pd.Timestamp("2026-12-01"))
