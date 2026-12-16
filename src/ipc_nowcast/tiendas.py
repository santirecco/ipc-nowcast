"""Índice de precios de las tiendas online propias (ropa, calzado, electrónica y hogar), en prueba paralela.

Se relevan desde el 18-nov-2026 (`scripts/scrapear_supermercados.py --tiendas`). Todavía NO entran al pronóstico:
ropa necesita un año de historia por la estacionalidad (liquidaciones de enero y julio, cambio de temporada) y
electrónica unos 6 meses. Mientras tanto se calcula el índice todos los días y se compara mes a mes con INDEC (GBA),
para decidir con datos cuando haya historia.

Lección de nov-2026: el precio final online está dominado por promociones (en el Black Friday del 27 al 29-nov entre
95% y 100% de los productos de Legacy, Tascani y Port Said estaban con descuento; el índice de una tienda saltaba
20-30% de un día a otro). Por eso el índice principal usa el precio de lista (sin promociones) y el de precio final
queda como referencia.

Método: por tienda, índice encadenado día a día con los mismos productos (Jevons: promedio de las variaciones
logarítmicas de los productos presentes los dos días; se descartan saltos de más de ±50% de un producto, que son
casi siempre cambios de producto o errores de carga). El rubro es el promedio geométrico de sus tiendas. La variación
mensual compara el promedio de los días de cada mes, como hace INDEC con sus precios.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import DATA
from .scrapers.vtex import RUBRO_TIENDA

DIR = DATA / "precios" / "tiendas" / "diario"
SALIDA_DIARIA = DATA / "nowcast" / "tiendas_diario.csv"
SALIDA_MENSUAL = DATA / "nowcast" / "tiendas_mensual.csv"
# rubro de las tiendas -> apertura de INDEC con la que se compara (GBA)
INDEC_RUBRO = {"ropa": "03.1", "calzado": "03.2", "electro": "09.1", "hogar": "04.3"}
SALTO_MAX = np.log(1.5)
MIN_DIAS_MES = 10  # días relevados mínimos para dar una variación mensual


def cargar(tienda: str) -> pd.DataFrame:
    filas = []
    for f in sorted(DIR.glob(f"*/*_{tienda}.parquet")):
        d = pd.read_parquet(f, columns=["item_id", "precio", "precio_lista"])
        filas.append(d.assign(fecha=pd.Timestamp(f.name[:10])))
    if not filas:
        return pd.DataFrame(columns=["item_id", "precio", "precio_lista", "fecha"])
    d = pd.concat(filas, ignore_index=True)
    return d[(d.precio > 0) & (d.precio_lista > 0)]


def indice_tienda(d: pd.DataFrame, col: str) -> pd.Series:
    """Índice encadenado (base 100 el primer día) con los productos presentes en días consecutivos de relevamiento."""
    p = d.pivot_table(index="fecha", columns="item_id", values=col, aggfunc="min").sort_index()
    r = np.log(p).diff()
    r = r.where(r.abs() <= SALTO_MAX)
    return 100 * np.exp(r.mean(axis=1, skipna=True).fillna(0).cumsum())


def indices_diarios() -> pd.DataFrame:
    """Columnas: fecha, rubro, tienda ('' = rubro), lista, final."""
    partes = []
    for tienda, rubro in RUBRO_TIENDA.items():
        d = cargar(tienda)
        if d.empty:
            continue
        partes.append(pd.DataFrame({"lista": indice_tienda(d, "precio_lista"), "final": indice_tienda(d, "precio")})
                      .assign(rubro=rubro, tienda=tienda))
    if not partes:
        return pd.DataFrame()
    t = pd.concat(partes).rename_axis("fecha").reset_index()
    # rubro: promedio geométrico de las tiendas, sobre los días en que todas relevaron
    rub = (t.assign(lista=np.log(t.lista), final=np.log(t.final))
           .groupby(["fecha", "rubro"])[["lista", "final"]].mean().pipe(np.exp).reset_index().assign(tienda=""))
    return pd.concat([rub, t], ignore_index=True)[["fecha", "rubro", "tienda", "lista", "final"]]


def variaciones_mensuales(diario: pd.DataFrame, indec: pd.DataFrame | None = None) -> pd.DataFrame:
    """Variación % del promedio del mes contra el del mes anterior, por rubro, con INDEC GBA al lado si se conoce."""
    x = diario[diario.tienda == ""].copy()
    x["mes"] = x.fecha.dt.to_period("M").dt.to_timestamp()
    m = x.groupby(["rubro", "mes"]).agg(lista=("lista", "mean"), final=("final", "mean"), dias=("fecha", "nunique"))
    filas = []
    for rubro, g in m.groupby(level=0):
        g = g.droplevel(0)
        for mes in g.index[1:]:
            ant = mes - pd.offsets.MonthBegin(1)
            if ant not in g.index or min(g.loc[mes, "dias"], g.loc[ant, "dias"]) < MIN_DIAS_MES:
                continue
            fila = {"mes": mes, "rubro": rubro, "apertura_indec": INDEC_RUBRO.get(rubro, ""),
                    "var_lista": (g.loc[mes, "lista"] / g.loc[ant, "lista"] - 1) * 100,
                    "var_final": (g.loc[mes, "final"] / g.loc[ant, "final"] - 1) * 100,
                    "dias": int(g.loc[mes, "dias"]), "indec_gba": np.nan}
            if indec is not None:
                s = indec[(indec.region == "GBA") & (indec.codigo == fila["apertura_indec"]) & (indec.periodo == mes)]
                if not s.empty:
                    fila["indec_gba"] = float(s.var_m.iloc[0])
            filas.append(fila)
    return pd.DataFrame(filas, columns=["mes", "rubro", "apertura_indec", "var_lista", "var_final", "dias", "indec_gba"])
