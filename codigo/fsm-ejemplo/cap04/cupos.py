"""Capítulo 04: los cupos de una semana por zona, habilidad y día, y cuáles se acaban primero.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap04.cupos
    python -m cap04.cupos --semana 2026-11-09 --reserva 0.25
    python -m cap04.cupos --crecimiento 2        (¿y si la demanda se duplica por una campaña de ventas?)

Cómo se calcula:
  1. Minutos útiles de cada técnico cada día: su turno menos 60 de almuerzo, y solo los días que trabaja.
  2. Se guarda una reserva para urgencias (15 % por omisión) que no se ofrece a nadie.
  3. Un técnico que cubre dos zonas reparte su tiempo por mitades.
  4. Cupos de (zona, habilidad, día) = minutos de los técnicos con esa habilidad en esa zona, dividido por
     la duración media de las órdenes que piden esa habilidad más 15 minutos de traslado.
     Un mismo técnico ofrece cupos en todas sus habilidades: si se llenan las instalaciones, ya no le
     quedan reparaciones. Por eso los cupos de dos habilidades no se suman.
  5. La demanda son las órdenes que tienen la cita en esa semana (datos/ordenes.csv), multiplicadas
     por --crecimiento si quieres simular más ventas.
"""
import argparse
from datetime import date, datetime, timedelta

import pandas as pd

from comun import leer, leer_turno, trabaja
from modelo.tipos import TIPOS

TRASLADO_MIN = 15
DIAS = ["lun", "mar", "mié", "jue", "vie", "sáb"]


def duracion_por_habilidad(ordenes):
    """Duración media de cada habilidad, ponderada por cuántas órdenes de cada tipo hubo."""
    conteo = ordenes.tipo.value_counts()
    dur = {}
    for hab in sorted({t.habilidad for t in TIPOS.values()}):
        tipos = [t for t in TIPOS.values() if t.habilidad == hab]
        n = sum(conteo.get(t.tipo, 0) for t in tipos)
        dur[hab] = sum(conteo.get(t.tipo, 0) * t.duracion_min for t in tipos) / n if n else tipos[0].duracion_min
    return dur


def capacidad(tecnicos, lunes, reserva):
    """Minutos ofrecibles por (zona, habilidad, día)."""
    filas = []
    for t in tecnicos.itertuples():
        _, entrada, salida = leer_turno(t.turno)
        jornada = (datetime.combine(lunes, salida) - datetime.combine(lunes, entrada)).seconds / 60 - 60
        zonas = t.zona.split(";")
        for k in range(6):
            dia = lunes + timedelta(days=k)
            if not trabaja(t.turno, dia):
                continue
            for z in zonas:
                for h in t.habilidades.split(";"):
                    filas.append(dict(zona=z, habilidad=h, dia=dia, minutos=jornada * (1 - reserva) / len(zonas)))
    return pd.DataFrame(filas).groupby(["zona", "habilidad", "dia"]).minutos.sum()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--semana", default="2026-11-16", help="el lunes de la semana (AAAA-MM-DD)")
    ap.add_argument("--reserva", type=float, default=0.15, help="parte del día guardada para urgencias")
    ap.add_argument("--crecimiento", type=float, default=1.0, help="multiplica la demanda (2 = el doble)")
    args = ap.parse_args()
    lunes = date.fromisoformat(args.semana)
    pd.set_option("display.width", 140)

    ordenes = leer("ordenes.csv").merge(leer("casas.csv")[["casa", "zona"]], on="casa", how="left")
    ordenes["zona"] = ordenes.zona.fillna(ordenes.nap.str[-2:].astype(float).map(lambda m: "ACA-1" if m <= 16 else "ACA-2"))
    dur = duracion_por_habilidad(ordenes)
    cap = capacidad(leer("tecnicos.csv"), lunes, args.reserva)
    cupos = (cap / cap.index.get_level_values("habilidad").map(lambda h: dur[h] + TRASLADO_MIN)).apply(int)

    semana = ordenes[(ordenes.ventana_inicio >= pd.Timestamp(lunes))
                     & (ordenes.ventana_inicio < pd.Timestamp(lunes + timedelta(days=6)))].copy()
    semana["dia"] = semana.ventana_inicio.dt.date
    demanda = (semana.groupby(["zona", "habilidad", "dia"]).size() * args.crecimiento).round().astype(int)

    tabla = pd.DataFrame({"cupos": cupos, "pedidas": demanda}).fillna(0).astype(int)
    tabla["libres"] = tabla.cupos - tabla.pedidas
    print(f"Semana del {lunes:%d/%m/%Y}, reserva para urgencias del {args.reserva:.0%}, "
          f"demanda x{args.crecimiento:g}.")
    print("Duración media por habilidad (min): " + ", ".join(f"{h} {d:.0f}" for h, d in dur.items()), "\n")

    libres = tabla.libres.unstack("dia", fill_value=0)
    libres.columns = [f"{DIAS[d.weekday()]} {d.day}" for d in libres.columns]
    print("Cupos libres (cupos menos órdenes pedidas); negativo = se prometió más de lo que había:")
    print(libres.to_string(), "\n")

    resumen = tabla.groupby(["zona", "habilidad"]).sum()
    resumen = resumen[resumen.cupos > 0]
    resumen["ocupacion_%"] = (100 * resumen.pedidas / resumen.cupos).round(0)
    print("La semana entera, de la más llena a la más vacía:")
    print(resumen.sort_values("ocupacion_%", ascending=False).to_string(), "\n")

    t = tabla[(tabla.cupos > 0) & (tabla.pedidas > 0)].reset_index()
    t["ocupacion"] = t.pedidas / t.cupos
    t = t.sort_values(["ocupacion", "dia"], ascending=[False, True])
    print("Las más cerca de quedarse sin cupos (el día más lleno de cada una):")
    for p in t.drop_duplicates(["zona", "habilidad"]).head(3).itertuples():
        aviso = "  <- SIN CUPOS" if p.libres <= 0 else f"  (se agota con {1 / p.ocupacion:.1f} veces esta demanda)"
        print(f"  {p.zona} {p.habilidad:<12} {DIAS[p.dia.weekday()]} {p.dia.day}: {p.pedidas} pedidas para "
              f"{p.cupos} cupos, {100 * p.ocupacion:.0f} %{aviso}")
    agotados = t[t.libres <= 0]
    print()
    print(f"Combinaciones de zona, habilidad y día sin cupos esta semana: {len(agotados)}")


if __name__ == "__main__":
    main()
