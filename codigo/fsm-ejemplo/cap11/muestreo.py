"""Capítulo 11: sortea la muestra semanal de auditoría con más peso a quien tuvo rechazos.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap11.muestreo                         (semana del 16 de noviembre, 20 órdenes)
    python -m cap11.muestreo --semana 2026-11-23 --muestra 15

datos/auditorias.csv tiene la revisión de fotos de TODAS las órdenes completadas. En la vida real solo
se revisa una muestra; aquí está completa para poder saber cuántos errores encuentra cada forma de sortear.

Las dos formas de sortear las órdenes de una semana:
  - Pareja: todas las órdenes tienen la misma probabilidad.
  - Con peso: la probabilidad de cada orden es proporcional a la tasa de rechazo de su cuadrilla en las
    semanas anteriores. Para no dejar en cero a quien no tuvo rechazos, se usa (rechazos + 1) / (revisadas + 2).
Cada cuadrilla es un técnico; Hugo y Ramón son las dos cuadrillas del contratista Cuadrillas del Valle.
"""
import argparse

import numpy as np
import pandas as pd

from comun import leer

SEMILLA = 7


def pesos_por_cuadrilla(historia):
    g = historia.groupby("tecnico").agg(revisadas=("orden", "count"),
                                         rechazos=("resultado", lambda s: (s == "rechazada").sum()))
    g["peso"] = (g.rechazos + 1) / (g.revisadas + 2)
    return g


def sortear(semana, n, pesos, rng):
    p = None if pesos is None else semana.tecnico.map(pesos).fillna(pesos.mean()).to_numpy()
    if p is not None:
        p = p / p.sum()
    elegidas = rng.choice(len(semana), size=min(n, len(semana)), replace=False, p=p)
    return semana.iloc[elegidas]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--semana", default="2026-11-16", help="el lunes de la semana que se audita")
    ap.add_argument("--muestra", type=int, default=20, help="cuántas órdenes se revisan por semana")
    ap.add_argument("--repeticiones", type=int, default=2000)
    args = ap.parse_args()
    pd.set_option("display.width", 140)

    a = leer("auditorias.csv")
    a["motivo"] = a.motivo.fillna("")
    nombres = leer("tecnicos.csv").set_index("id").nombre
    lunes = pd.Timestamp(args.semana)
    historia, semana = a[a.semana < lunes], a[a.semana == lunes].reset_index(drop=True)
    g = pesos_por_cuadrilla(historia)
    g.index = [f"{i} {nombres[i]}" for i in g.index]
    print(f"Semana del {lunes:%d/%m/%Y}: {len(semana)} órdenes completadas, se auditan {args.muestra}.")
    print(f"Pesos según las {len(historia)} órdenes revisadas en las semanas anteriores:")
    print(g.assign(tasa_rechazo_pct=(100 * g.rechazos / g.revisadas).round(1)).to_string(), "\n")

    pesos = pesos_por_cuadrilla(historia).peso
    rng = np.random.default_rng(SEMILLA)
    una = sortear(semana, args.muestra, pesos, rng)
    print("Una muestra con peso (la de esta semana):")
    print(una.assign(nombre=una.tecnico.map(nombres))[["orden", "nombre", "empresa", "resultado", "motivo"]]
          .to_string(index=False), "\n")

    errores_reales = int((semana.resultado == "rechazada").sum())
    encontrados = {"pareja": [], "con peso": []}
    for _ in range(args.repeticiones):
        encontrados["pareja"].append((sortear(semana, args.muestra, None, rng).resultado == "rechazada").sum())
        encontrados["con peso"].append((sortear(semana, args.muestra, pesos, rng).resultado == "rechazada").sum())
    print(f"La semana tiene {errores_reales} órdenes con error. Revisando {args.muestra}, "
          f"en promedio de {args.repeticiones} sorteos se encuentran:")
    for k, v in encontrados.items():
        v = np.array(v)
        print(f"  {k:<9} {v.mean():.2f} errores  (en el {100 * (v == 0).mean():.0f} % de las semanas no encuentra ninguno)")
    print("\nPor cuadrilla, cuántas órdenes revisa en promedio cada forma de sortear:")
    filas = []
    for nombre_forma, p in (("pareja", None), ("con peso", pesos)):
        cuenta = pd.Series(0.0, index=semana.tecnico.unique())
        for _ in range(500):
            cuenta = cuenta.add(sortear(semana, args.muestra, p, rng).tecnico.value_counts(), fill_value=0)
        filas.append((cuenta / 500).rename(nombre_forma))
    tabla = pd.concat(filas, axis=1).round(1)
    tabla["ordenes_semana"] = semana.tecnico.value_counts()
    tabla["con_error"] = semana[semana.resultado == "rechazada"].tecnico.value_counts()
    tabla = tabla.fillna(0)
    tabla.index = [f"{i} {nombres[i]}" for i in tabla.index]
    print(tabla.sort_index().to_string())


if __name__ == "__main__":
    main()
