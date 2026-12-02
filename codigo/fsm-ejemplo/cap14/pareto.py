"""Capítulo 14: cruza las reincidencias con el modelo de ONT y la caja de manzana y arma un Pareto de causas.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap14.pareto

Usa la definición del capítulo 13 (cap13/reincidencias.py) con una ventana de 30 días, pero toma como base
los dos meses completos, para tener más casos (las órdenes de fines de noviembre tienen menos días para
volver: eso se llama una ventana censurada). Exclusiones: avería masiva y daño del cliente.

Un Pareto ordena las causas de la más frecuente a la menos frecuente y suma el porcentaje acumulado:
la pregunta es cuántas causas explican la mitad (o el 80 %) de las visitas repetidas.
"""
import pandas as pd

from cap13.reincidencias import marcar, preparar
from comun import leer

DUENO = {"INST": "persona (la instalación)", "EQUIPO": "equipo", "RED": "lugar (la red)",
         "CASA": "la casa del cliente", "SIN": "sin falla encontrada"}


def pareto(serie):
    t = serie.value_counts().rename("visitas").to_frame()
    t["%"] = (100 * t.visitas / t.visitas.sum()).round(1)
    t["% acumulado"] = t["%"].cumsum().round(1)
    return t


def barra(pct, ancho=30):
    return "#" * round(pct / 100 * ancho)


def main():
    pd.set_option("display.width", 150)
    o = preparar()
    base = marcar(o, 30, desde="2026-10-01", hasta="2026-11-30 23:59")
    v = base[base.vuelve].merge(
        o[["orden", "modelo_ont", "nap", "nombre"]].rename(columns={"orden": "orden_vuelve", "modelo_ont": "modelo",
                                                                    "nap": "caja", "nombre": "atiende"}),
        on="orden_vuelve")
    print(f"{len(base)} órdenes completadas en octubre y noviembre; {len(v)} volvieron dentro de 30 días.\n")

    print("=== Pareto de causas (la causa con que se cerró la visita repetida) ===")
    p = pareto(v.codigo_causa_vuelve)
    p["de quién es"] = [DUENO[c.split("-")[0]] for c in p.index]
    p[""] = [barra(x) for x in p["%"]]
    print(p.to_string(), "\n")
    mitad = int((p["% acumulado"] < 50).sum()) + 1
    print(f"-> {mitad} causa(s) explican la mitad de las visitas repetidas; la primera es de: {p['de quién es'].iloc[0]}.\n")

    print("=== Por modelo de ONT: contar no alcanza, hay que dividir por cuántas hay ===")
    parque = pd.concat([leer("casas.csv").modelo_ont.dropna(),
                        o[o.tipo == "instalacion"].dropna(subset=["serial_instalado"]).modelo_ont])
    m = pd.DataFrame({"reincidencias": v.modelo.value_counts(), "ont_en_la_calle": parque.value_counts()})
    m["por_cada_100_ont"] = (100 * m.reincidencias / m.ont_en_la_calle).round(1)
    m["fallas_de_equipo"] = v[v.codigo_causa_vuelve.str.startswith("EQUIPO")].modelo.value_counts()
    m["equipo_por_100_ont"] = (100 * m.fallas_de_equipo / m.ont_en_la_calle).round(1)
    print(m.fillna(0).sort_values("equipo_por_100_ont", ascending=False).to_string(), "\n")

    print("=== Por caja de manzana (las 5 con más visitas repetidas) ===")
    cajas = pd.DataFrame({"reincidencias": v.caja.value_counts(),
                          "causa_mas_comun": v.groupby("caja").codigo_causa_vuelve.agg(lambda s: s.mode().iloc[0])})
    print(cajas.sort_values("reincidencias", ascending=False).head(5).to_string(), "\n")

    print("=== Causa contra modelo (visitas repetidas) ===")
    print(pd.crosstab(v.codigo_causa_vuelve, v.modelo, margins=True, margins_name="total").to_string(), "\n")

    print("=== Causa contra técnico que hizo la primera visita ===")
    print(pd.crosstab(v.codigo_causa_vuelve, v.nombre).to_string())


if __name__ == "__main__":
    main()
