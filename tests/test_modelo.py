"""Controles del modelo de pronóstico y de la clasificación de productos."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ipc_nowcast import DATA, modelo, supermercados  # noqa: E402


def test_clasificacion_basica():
    casos = {
        ("/Frutas y verduras/Verduras/", "Pepino x kg."): "01.1.7",
        ("/Desayuno y merienda/Galletitas bizcochitos y tostadas/Galletitas de agua/", "Criollitas"): "01.1.1",
        ("/Lácteos y productos frescos/Leches/Leches descremadas/", "Leche"): "01.1.4",
        ("/Almacén/Desayuno y Merienda/Yerbas/", "Yerba"): "01.2.1",
        ("/Bebidas/Vinos/Vinos tintos/", "Malbec"): "02.1",
        ("/Limpieza/Lavandinas/", "Lavandina"): "05.6",
        ("/Electro y tecnología/TV y soportes/", "Smart TV"): None,
    }
    for (cat, nom), esperado in casos.items():
        assert supermercados.clasificar(cat, nom) == esperado, (cat, nom)


def test_arrastre():
    m = pd.Timestamp("2026-11-01")
    assert modelo.impacto_en_mes(3.0, pd.Timestamp("2026-11-01").date(), m) == 3.0
    assert abs(modelo.impacto_en_mes(3.0, pd.Timestamp("2026-11-16").date(), m) - 1.5) < 1e-9
    assert abs(modelo.impacto_en_mes(3.0, pd.Timestamp("2026-10-17").date(), m) - 3.0 * 16 / 31) < 1e-9


def test_nowcast_razonable():
    d = pd.read_parquet(DATA / "processed" / "indec_divisiones.parquet")
    a = pd.read_parquet(DATA / "processed" / "indec_aperturas.parquet")
    nc = modelo.Nowcast(d, a, None)
    mes = d.periodo.max() + pd.offsets.MonthBegin(1)
    r = nc.calcular(mes)
    assert -2 < r["estimacion"] < 15
    assert abs(r["celdas"]["peso_%"].sum() - 100) < 1e-6


def test_mes_anterior_solo_aporta_arrastre():
    """Un aumento vigente desde el día 1 del mes anterior no debe afectar al mes siguiente."""
    d = pd.read_parquet(DATA / "processed" / "indec_divisiones.parquet")
    a = pd.read_parquet(DATA / "processed" / "indec_aperturas.parquet")
    nc = modelo.Nowcast(d, a, None)
    info = nc.informacion_del_mes(pd.Timestamp("2026-12-01"), usar_super=False)
    # solo pueden dejar arrastre los ítems de noviembre que entraron después del día 1
    tardios = {it["nombre"] for it in modelo.leer_regulados(pd.Timestamp("2026-11-01"))
               if pd.Timestamp(it["vigencia"]).day > 1}
    assert not [i for i in info if i["fuente"] == "arrastre del mes anterior" and i["detalle"] not in tardios]
    # las reglas (ej. subsidios al gas) pueden restar: la brecha con/sin subsidio es negativa cuando sube la bonificación
    assert all(i["valor"] > 0 for i in info if not i["fuente"].startswith("regla"))
