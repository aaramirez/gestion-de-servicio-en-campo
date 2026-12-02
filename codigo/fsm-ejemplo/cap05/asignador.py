"""Capítulo 05: un asignador por reglas (habilidad, zona y carga) contra la asignación manual de un día.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap05.asignador                     (el martes 10 de noviembre, el día típico)
    python -m cap05.asignador --dia 2026-11-17

Las reglas, en orden. Primero se filtra quién puede y después se elige quién conviene:
  1. Habilidad: el técnico tiene la habilidad que pide la orden.
  2. Zona: el técnico cubre la zona de la casa.
  3. Turno: el técnico trabaja ese día.
  4. Cupo en la franja: en la ventana de cita de 3 horas le caben la visita y 15 minutos de traslado
     (210 minutos por franja, lo mismo que usa el generador de datos).
  5. Carga del día: no pasa de 480 minutos (8 horas).
  Entre los que quedan, gana el de menor carga en el día; si empatan, el que está más cerca de su
  visita anterior. Las órdenes se reparten por prioridad y después por hora de la cita.
"""
import argparse
from collections import defaultdict

import pandas as pd

from comun import leer, minutos_viaje, trabaja, CENTRAL_NORTE
from modelo.tipos import TIPOS

CAP_FRANJA, CAP_DIA, TRASLADO = 210, 480, 15
ORDEN_PRIORIDAD = {"urgente": 0, "alta": 1, "normal": 2, "baja": 3}


def ordenes_del_dia(dia):
    o = leer("ordenes.csv")
    o = o[o.ventana_inicio.dt.date.astype(str) == dia].copy()
    casas = leer("casas.csv")[["casa", "zona", "lat", "lon"]]
    o = o.merge(casas, on="casa", how="left")
    o["minutos"] = o.tipo.map(lambda t: TIPOS[t].duracion_min + TRASLADO)
    o["franja"] = o.ventana_inicio.dt.hour
    return o


def asignar(ordenes, tecnicos, dia):
    """Devuelve (asignación {orden: tecnico}, sin_asignar {orden: regla que la dejó afuera})."""
    carga_dia = defaultdict(float)
    carga_franja = defaultdict(float)
    ultima = {t.id: CENTRAL_NORTE for t in tecnicos.itertuples()}
    asignacion, sin_asignar = {}, {}
    cola = ordenes.assign(p=ordenes.prioridad.map(ORDEN_PRIORIDAD)).sort_values(["p", "ventana_inicio", "orden"])
    for o in cola.itertuples():
        candidatos = list(tecnicos.itertuples())
        filtros = [
            ("habilidad", lambda t: o.habilidad in t.habilidades.split(";")),
            ("zona", lambda t: o.zona in t.zona.split(";")),
            ("turno", lambda t: trabaja(t.turno, pd.Timestamp(dia).date())),
            ("cupo en la franja", lambda t: carga_franja[(t.id, o.franja)] + o.minutos <= CAP_FRANJA),
            ("carga del día", lambda t: carga_dia[t.id] + o.minutos <= CAP_DIA),
        ]
        for regla, cumple in filtros:
            candidatos = [t for t in candidatos if cumple(t)]
            if not candidatos:
                sin_asignar[o.orden] = regla
                break
        else:
            elegido = min(candidatos, key=lambda t: (carga_dia[t.id],
                                                     minutos_viaje(*ultima[t.id], o.lat, o.lon)))
            asignacion[o.orden] = elegido.id
            carga_dia[elegido.id] += o.minutos
            carga_franja[(elegido.id, o.franja)] += o.minutos
            ultima[elegido.id] = (o.lat, o.lon)
    return asignacion, sin_asignar


def resumen(ordenes, asignacion, tecnicos):
    """Órdenes, minutos y reglas rotas por técnico para una asignación."""
    filas = []
    for t in tecnicos.itertuples():
        suyas = ordenes[ordenes.orden.map(asignacion.get) == t.id]
        fuera_zona = int((~suyas.zona.isin(t.zona.split(";"))).sum())
        franjas = suyas.groupby("franja").minutos.sum()
        filas.append(dict(tecnico=f"{t.id} {t.nombre}", ordenes=len(suyas), minutos=int(suyas.minutos.sum()),
                          fuera_de_zona=fuera_zona, franjas_pasadas=int((franjas > CAP_FRANJA).sum()),
                          horas_extra=max(0, round((suyas.minutos.sum() - CAP_DIA) / 60, 1))))
    return pd.DataFrame(filas).set_index("tecnico")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dia", default="2026-11-10")
    args = ap.parse_args()
    pd.set_option("display.width", 140)
    tecnicos = leer("tecnicos.csv")
    ordenes = ordenes_del_dia(args.dia)
    print(f"{args.dia}: {len(ordenes)} órdenes con cita ese día "
          f"({', '.join(f'{n} {t}' for t, n in ordenes.tipo.value_counts().items())})\n")

    manual = dict(zip(ordenes.orden, ordenes.tecnico))
    reglas, sin_asignar = asignar(ordenes, tecnicos, args.dia)

    m, r = resumen(ordenes, manual, tecnicos), resumen(ordenes, reglas, tecnicos)
    tabla = m.merge(r, left_index=True, right_index=True, suffixes=("", "_r"))[["ordenes", "minutos", "fuera_de_zona", "franjas_pasadas",
                                                 "horas_extra", "ordenes_r", "minutos_r"]]
    tabla.columns = ["manual", "min_manual", "fuera_zona", "franjas_pasadas", "horas_extra", "reglas", "min_reglas"]
    print("Asignación manual (la del despachador) contra la del asignador por reglas:")
    print(tabla.to_string(), "\n")
    distintas = sum(1 for k in reglas if reglas[k] != manual.get(k))
    print(f"El asignador cambia de técnico {distintas} de {len(ordenes)} órdenes.")
    print(f"Manual: {int(m.fuera_de_zona.sum())} órdenes fuera de la zona del técnico, "
          f"{int(m.franjas_pasadas.sum())} franjas con más trabajo del que cabe, "
          f"{m.horas_extra.sum():.1f} horas extra.")
    if sin_asignar:
        print(f"\nQuedan {len(sin_asignar)} órdenes sin asignar por reglas:")
        info = ordenes.set_index("orden")
        for orden, regla in sin_asignar.items():
            f = info.loc[orden]
            print(f"   {orden}  {f.tipo:<12} casa {f.casa:<4} {f.zona}  cita {f.ventana_inicio:%H:%M}  -> falla la regla «{regla}»")
    else:
        print("\nEl asignador por reglas asignó todas las órdenes.")


if __name__ == "__main__":
    main()
