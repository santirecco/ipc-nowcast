"""Índice de las tiendas online (ropa, calzado, electrónica, hogar) en prueba paralela: no entra al pronóstico.

Salidas: data/nowcast/tiendas_diario.csv y data/nowcast/tiendas_mensual.csv (variación mensual con precio de lista y
con precio final, y el dato de INDEC GBA de la apertura equivalente cuando ya se publicó). Ver src/ipc_nowcast/tiendas.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd  # noqa: E402

from ipc_nowcast import DATA, tiendas  # noqa: E402


def main():
    diario = tiendas.indices_diarios()
    if diario.empty:
        print("tiendas: sin datos")
        return
    tiendas.SALIDA_DIARIA.parent.mkdir(parents=True, exist_ok=True)
    diario.to_csv(tiendas.SALIDA_DIARIA, index=False, float_format="%.3f")
    ap = DATA / "processed" / "indec_aperturas.parquet"
    indec = pd.read_parquet(ap) if ap.exists() else None
    if indec is not None:
        indec = indec.assign(periodo=pd.to_datetime(indec.periodo))
    m = tiendas.variaciones_mensuales(diario, indec)
    m.to_csv(tiendas.SALIDA_MENSUAL, index=False, float_format="%.3f")
    ult = diario[diario.tienda == ""].groupby("rubro").last()
    print(f"tiendas: índice al {diario.fecha.max():%d/%m/%Y} (base 100 = primer día)")
    print(ult[["lista", "final"]].round(1).to_string())
    if not m.empty:
        print(m.to_string(index=False, float_format=lambda v: f"{v:.2f}"))


if __name__ == "__main__":
    main()
