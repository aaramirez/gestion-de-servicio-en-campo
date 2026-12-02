"""Capítulo 13: la reincidencia de reparación y la falla temprana de instalación, por técnico y por zona.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap13.reincidencias
    python -m cap13.reincidencias --criterio misma        (solo cuenta si vuelve por la misma causa)

La definición, escrita antes de medir:
  - Base: las órdenes COMPLETADAS en octubre (así hasta la ventana de 30 días se puede observar entera
    con los datos, que llegan al 30 de noviembre).
  - Reincidencia de reparación: después de una reparación (o garantía) completada, la misma casa abre
    otra reparación dentro de la ventana, contada en días desde el cierre.
  - Falla temprana de instalación: lo mismo, pero la primera orden es una instalación o un traslado.
  - La orden que vuelve cuenta si no fue cancelada.
  - Se atribuye al técnico que cerró la primera orden.
  - Exclusiones: la avería masiva (causa RED-AVERIA-MASIVA) y el daño en la casa del cliente (CASA-*).
"""
import argparse

import pandas as pd

from comun import leer

REPARACIONES = ("reparacion", "garantia")
INSTALACIONES = ("instalacion", "traslado")
BASE_DESDE, BASE_HASTA = "2026-10-01", "2026-10-31 23:59"


def preparar():
    """Las órdenes con su momento de cierre (el evento 'completada') y el nombre del técnico."""
    o = leer("ordenes.csv")
    e = leer("eventos.csv")
    cierre = e[e.estado == "completada"].groupby("orden").momento.max().rename("cierre")
    o = o.merge(cierre, on="orden", how="left")
    t = leer("tecnicos.csv")[["id", "nombre", "empresa"]].rename(columns={"id": "tecnico"})
    o = o.merge(t, on="tecnico", how="left")
    c = leer("casas.csv")[["casa", "zona"]]
    return o.merge(c, on="casa", how="left")


def marcar(o, dias, criterio="cualquiera", excluir_masiva=True, excluir_cliente=True,
           desde=BASE_DESDE, hasta=BASE_HASTA):
    """Devuelve la base (por omisión, las órdenes cerradas en octubre) con una columna 'vuelve'
    (True/False), la orden que volvió y su causa."""
    base = o[(o.estado_final == "completada") & o.cierre.between(desde, hasta)
             & o.tipo.isin(REPARACIONES + INSTALACIONES)].copy()
    vuelven = o[o.tipo.isin(REPARACIONES) & (o.estado_final != "cancelada")]
    if excluir_masiva:
        vuelven = vuelven[vuelven.codigo_causa != "RED-AVERIA-MASIVA"]
    if excluir_cliente:
        vuelven = vuelven[~vuelven.codigo_causa.fillna("").str.startswith("CASA-")]
    pares = base[["orden", "casa", "cierre", "codigo_causa"]].merge(
        vuelven[["orden", "casa", "creada", "codigo_causa"]], on="casa", suffixes=("", "_vuelve"))
    pares = pares[(pares.creada > pares.cierre) & (pares.creada <= pares.cierre + pd.Timedelta(days=dias))]
    if criterio == "misma":
        pares = pares[pares.codigo_causa == pares.codigo_causa_vuelve]
    primera = pares.sort_values("creada").drop_duplicates("orden")
    base = base.merge(primera[["orden", "orden_vuelve", "codigo_causa_vuelve"]], on="orden", how="left")
    base["vuelve"] = base.orden_vuelve.notna()
    base["clase"] = base.tipo.map(lambda t: "reparacion" if t in REPARACIONES else "instalacion")
    return base


def tasas(base, por="nombre"):
    """Tasa de reincidencia (%) por técnico o por zona, separando reparación e instalación."""
    t = base.groupby(["clase", por]).agg(ordenes=("orden", "count"), vuelven=("vuelve", "sum"))
    t["tasa_%"] = (100 * t.vuelven / t.ordenes).round(1)
    return t.reset_index()


def ranking(base, clase):
    """Puesto de cada técnico: 1 es el que más reincide (peor)."""
    t = tasas(base)
    t = t[t.clase == clase].sort_values(["tasa_%", "vuelven"], ascending=False)
    t["puesto"] = t["tasa_%"].rank(method="min", ascending=False).astype(int)   # misma tasa, mismo puesto
    return t.set_index("nombre")[["ordenes", "vuelven", "tasa_%", "puesto"]]


def comparar(r1, r2, e1, e2):
    c = r1.merge(r2, left_index=True, right_index=True, suffixes=(f"_{e1}", f"_{e2}"))
    c["cambio"] = c[f"puesto_{e1}"] - c[f"puesto_{e2}"]
    return c[[f"tasa_%_{e1}", f"puesto_{e1}", f"tasa_%_{e2}", f"puesto_{e2}", "cambio"]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--criterio", choices=["cualquiera", "misma"], default="cualquiera")
    args = ap.parse_args()
    pd.set_option("display.width", 140)
    o = preparar()

    print(f"Criterio: vuelve por {'cualquier causa' if args.criterio == 'cualquiera' else 'la misma causa'}. "
          "Base: órdenes completadas en octubre.\n")
    clases = (("reparacion", "REINCIDENCIA DE REPARACIÓN"), ("instalacion", "FALLA TEMPRANA DE INSTALACIÓN"))
    if args.criterio == "misma":
        clases = clases[:1]
        print("(Con «misma causa» solo se mide la reparación: una instalación no tiene código de causa.)")
        print()
    for clase, titulo in clases:
        print(f"=== {titulo}: tasa por ventana ===")
        filas = []
        for dias in (7, 15, 30):
            b = marcar(o, dias, args.criterio)
            b = b[b.clase == clase]
            filas.append(dict(ventana=f"{dias} días", ordenes=len(b), vuelven=int(b.vuelve.sum()),
                              **{"tasa_%": round(100 * b.vuelve.mean(), 1)}))
        print(pd.DataFrame(filas).to_string(index=False), "\n")

    b7, b30 = marcar(o, 7, args.criterio), marcar(o, 30, args.criterio)
    cambian = 0
    for clase, titulo in (("reparacion", "reparación"), ("instalacion", "instalación"))[:len(clases)]:
        c = comparar(ranking(b7, clase), ranking(b30, clase), "7d", "30d")
        n = int((c.cambio != 0).sum())
        cambian += n
        print(f"=== Ranking de {titulo} por técnico (1 = el que más reincide): 7 contra 30 días ===")
        print(c.to_string(), f"\n-> {n} de {len(c)} técnicos cambian de puesto\n")

    print("=== Por zona (30 días) ===")
    print(tasas(b30, "zona").to_string(index=False), "\n")

    sucia = marcar(o, 30, args.criterio, excluir_masiva=False)
    c = comparar(ranking(b30, "reparacion"), ranking(sucia, "reparacion"), "excluida", "sin_excluir")
    extra = int(sucia.vuelve.sum() - b30.vuelve.sum())
    print("=== La avería masiva del 1 de noviembre (PS-3108): reparación a 30 días, excluyéndola o no ===")
    print(c.to_string())
    print(f"-> sin excluirla aparecen {extra} reincidencias falsas\n")
    print(f"En total, {cambian} técnicos cambian de puesto al pasar de 7 a 30 días.")


if __name__ == "__main__":
    main()
