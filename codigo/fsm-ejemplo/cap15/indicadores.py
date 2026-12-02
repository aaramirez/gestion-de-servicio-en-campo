"""Capítulo 15: los indicadores de noviembre a partir de las órdenes y sus eventos, y un tablero simple.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap15.indicadores
    python -m cap15.indicadores --html tablero.html      (además, guarda el tablero como página web)

Horas corridas: las del reloj, noche y domingo incluidos.
Horas hábiles: solo de lunes a sábado, de 8:00 a 18:00 (el horario en que hay técnicos en la calle).
El SLA es el mismo número en los dos relojes: instalación en 120 horas (5 días), reparación en 24 horas.
"""
import argparse
from datetime import datetime, time, timedelta

import pandas as pd

from cap13.reincidencias import marcar, preparar
from comun import leer

MES_DESDE, MES_HASTA = pd.Timestamp("2026-11-01"), pd.Timestamp("2026-12-01")
SLA_HORAS = {"instalacion": 120, "reparacion": 24}
HABIL_DIAS, HABIL_INICIO, HABIL_FIN = range(0, 6), 8, 18

# Costos de ejemplo (US$), inventados para el curso.
MANO_DE_OBRA = {"instalacion": 35, "reparacion": 18, "garantia": 18, "traslado": 30, "cambio_equipo": 12,
                "cambio_plan": 12, "preventivo": 25, "retiro": 8, "visita_comercial": 10}
MATERIALES = {"instalacion": 62, "cambio_equipo": 45, "traslado": 17, "reparacion": 4, "garantia": 4}
TRASLADO_POR_VISITA = 6.5


def horas_habiles(a: datetime, b: datetime) -> float:
    total, dia = 0.0, a.date()
    while dia <= b.date():
        if dia.weekday() in HABIL_DIAS:
            s = max(a, datetime.combine(dia, time(HABIL_INICIO)))
            e = min(b, datetime.combine(dia, time(HABIL_FIN)))
            if e > s:
                total += (e - s).total_seconds() / 3600
        dia += timedelta(days=1)
    return total


def pct(serie):
    return round(100 * serie.mean(), 1) if len(serie) else float("nan")


def calcular():
    o = preparar()
    e = leer("eventos.csv")
    visitas = e[e.estado == "en_sitio"].groupby("orden").size().rename("visitas")
    llegada = e[e.estado == "en_sitio"].groupby("orden").momento.max().rename("llegada")
    camino = e[e.estado == "en_camino"].groupby("orden").momento.max().rename("salida")
    fallidas = e[e.estado.isin(["fallida", "suspendida"])].groupby("orden").size().rename("fallidas")
    o = o.join(visitas, on="orden").join(llegada, on="orden").join(camino, on="orden").join(fallidas, on="orden")
    o[["visitas", "fallidas"]] = o[["visitas", "fallidas"]].fillna(0)
    o["grupo"] = o.tipo.replace({"garantia": "reparacion", "traslado": "instalacion"})
    hechas = o[(o.estado_final == "completada") & (o.cierre >= MES_DESDE) & (o.cierre < MES_HASTA)].copy()
    hechas["h_corridas"] = (hechas.cierre - hechas.creada).dt.total_seconds() / 3600
    hechas["h_habiles"] = [horas_habiles(a, b) for a, b in zip(hechas.creada, hechas.cierre)]
    hechas["en_ventana"] = hechas.llegada.between(hechas.ventana_inicio, hechas.ventana_fin).astype("object")
    hechas.loc[hechas.ventana_inicio.isna(), "en_ventana"] = None      # el preventivo no tiene cita
    hechas["primera_visita"] = hechas.fallidas == 0
    hechas["trabajo_min"] = (hechas.cierre - hechas.llegada).dt.total_seconds() / 60
    hechas["viaje_min"] = (hechas.llegada - hechas.salida).dt.total_seconds() / 60
    hechas["costo"] = (hechas.tipo.map(MANO_DE_OBRA) + hechas.tipo.map(MATERIALES).fillna(0)
                       + TRASLADO_POR_VISITA * (hechas.visitas.clip(lower=1)))
    return o, e, hechas


def relojes(hechas):
    filas = []
    for grupo, sla in SLA_HORAS.items():
        g = hechas[hechas.grupo == grupo]
        for reloj in ("corridas", "habiles"):
            col = f"h_{reloj}"
            filas.append(dict(grupo=grupo, reloj=reloj, ordenes=len(g), mediana_h=round(g[col].median(), 1),
                              **{f"dentro_de_{sla}h_%": pct(g[col] <= sla)}))
    t = pd.DataFrame(filas)
    t["dentro_del_SLA_%"] = t.pop("dentro_de_120h_%").fillna(t.pop("dentro_de_24h_%"))
    return t


def backlog(o, e):
    """Órdenes abiertas (no completadas ni canceladas) al final de cada semana de noviembre."""
    filas = []
    for corte in pd.to_datetime(["2026-11-07 23:59", "2026-11-14 23:59", "2026-11-21 23:59",
                                 "2026-11-28 23:59", "2026-11-30 23:59"]):
        ultimo = e[e.momento <= corte].sort_values("momento").groupby("orden").estado.last()
        abiertas = ultimo[~ultimo.isin(["completada", "cancelada"])].index
        edad = (corte - o.set_index("orden").loc[abiertas, "creada"]).dt.days
        filas.append(dict(corte=corte.date(), abiertas=len(abiertas), edad_media_dias=round(edad.mean(), 1),
                          mas_de_3_dias=int((edad > 3).sum())))
    return pd.DataFrame(filas)


def tablero(hechas, o):
    rep = hechas[hechas.grupo == "reparacion"]
    base = marcar(o, 30)
    reinc = base[base.clase == "reparacion"].groupby("zona").vuelve.mean().mul(100).round(1)
    t = hechas.groupby("zona").agg(completadas=("orden", "count"),
                                   cita_en_ventana_pct=("en_ventana", lambda s: pct(s.dropna())),
                                   primera_visita_pct=("primera_visita", pct),
                                   costo_medio_usd=("costo", lambda s: round(s.mean(), 2)))
    t["sla_reparacion_pct_corridas"] = rep.groupby("zona").h_corridas.apply(lambda s: pct(s <= 24))
    t["sla_reparacion_pct_habiles"] = rep.groupby("zona").h_habiles.apply(lambda s: pct(s <= 24))
    t["reincidencia_30d_pct"] = reinc
    e = hechas.groupby("empresa").agg(completadas=("orden", "count"), cita_en_ventana_pct=("en_ventana", lambda s: pct(s.dropna())),
                                      primera_visita_pct=("primera_visita", pct),
                                      costo_medio_usd=("costo", lambda s: round(s.mean(), 2)))
    return t, e


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", help="guarda el tablero en este archivo .html")
    args = ap.parse_args()
    pd.set_option("display.width", 160)
    o, e, hechas = calcular()

    print(f"Noviembre de 2026: {len(hechas)} órdenes completadas.\n")
    r = relojes(hechas)
    print("=== Tiempos contra el SLA, con los dos relojes ===")
    print(r.to_string(index=False))
    dif = r.pivot(index="grupo", columns="reloj", values="dentro_del_SLA_%")
    dif["diferencia"] = dif.habiles - dif.corridas
    mas = dif.diferencia.abs().idxmax()
    print(f"-> el que más cambia es el SLA de {mas}: {dif.loc[mas, 'corridas']} % en horas corridas "
          f"y {dif.loc[mas, 'habiles']} % en horas hábiles\n")

    print("=== Indicadores del mes ===")
    print(f"  cumplimiento de cita (llega dentro de la ventana): {pct(hechas.en_ventana.dropna())} %")
    print(f"  resueltas en la primera visita:                     {pct(hechas.primera_visita)} %")
    print(f"  visitas fallidas por cliente ausente:               "
          f"{int(((e.estado == 'fallida') & (e.motivo == 'CLIENTE_AUSENTE') & (e.momento >= MES_DESDE)).sum())}")
    print(f"  costo medio por orden completada:                   US$ {hechas.costo.mean():.2f}\n")

    print("=== Productividad por técnico ===")
    p = hechas.assign(dia=hechas.cierre.dt.date).groupby("nombre").agg(
        completadas=("orden", "count"), dias=("dia", "nunique"),
        trabajo_h=("trabajo_min", lambda s: round(s.sum() / 60, 1)), viaje_h=("viaje_min", lambda s: round(s.sum() / 60, 1)))
    p["por_dia"] = (p.completadas / p.dias).round(1)
    p["productivo_%"] = (100 * p.trabajo_h / (p.trabajo_h + p.viaje_h)).round(0)
    print(p.sort_values("por_dia", ascending=False).to_string(), "\n")

    print("=== Backlog: órdenes abiertas al final de cada semana ===")
    b = backlog(o, e)
    print(b.to_string(index=False), "\n")

    t, emp = tablero(hechas, o)
    print("=== Tablero por zona ===")
    print(t.to_string(), "\n")
    print("=== Tablero por empresa ===")
    print(emp.to_string())

    if args.html:
        partes = ["<h2>Tiempos contra el SLA</h2>", r.to_html(index=False), "<h2>Por zona</h2>", t.to_html(),
                  "<h2>Por empresa</h2>", emp.to_html(), "<h2>Productividad</h2>", p.to_html(),
                  "<h2>Backlog</h2>", b.to_html(index=False)]
        with open(args.html, "w", encoding="utf-8") as f:
            f.write("<!doctype html><meta charset='utf-8'><title>Tablero de campo</title>"
                    "<style>body{font-family:sans-serif;margin:2rem}table{border-collapse:collapse}"
                    "td,th{border:1px solid #ccc;padding:4px 8px;text-align:right}</style>"
                    "<h1>Tablero de campo: Fibra Ejemplo, Las Acacias, noviembre de 2026</h1>" + "".join(partes))
        print(f"\nTablero guardado en {args.html}")


if __name__ == "__main__":
    main()
