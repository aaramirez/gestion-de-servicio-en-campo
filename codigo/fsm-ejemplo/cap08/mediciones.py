"""Capítulo 08: marca las instalaciones fuera de umbral (potencia y velocidad) con su motivo.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap08.mediciones
    python -m cap08.mediciones --umbral -25          (prueba otro umbral de potencia)

Reglas de aceptación de Fibra Ejemplo:
  - Potencia en la roseta: -24 dBm o mejor (el umbral del operador; la ONT clase B+ aguanta hasta -27,
    pero el margen se guarda para el envejecimiento de la planta). Más fuerte que -8 dBm satura la ONT.
  - Velocidad: al menos el 90 % del plan, medida POR CABLE. Una prueba por Wi-Fi que no llega no prueba
    que la instalación esté mal: hay que repetirla por cable.
"""
import argparse

import pandas as pd

from comun import UMBRAL_POTENCIA_DBM, VELOCIDAD_MINIMA, leer


def motivos(fila, umbral):
    m = []
    if fila.potencia_dbm < umbral:
        m.append(f"potencia baja ({fila.potencia_dbm} dBm, el umbral es {umbral})")
    elif fila.potencia_dbm > -8:
        m.append(f"potencia demasiado alta ({fila.potencia_dbm} dBm): satura la ONT")
    if fila.velocidad_mbps < VELOCIDAD_MINIMA * fila.plan_mbps:
        if fila.medio == "wifi":
            m.append(f"velocidad baja medida por Wi-Fi ({fila.velocidad_mbps} de {fila.plan_mbps} Mbps): repetir por cable")
        else:
            m.append(f"velocidad baja por cable ({fila.velocidad_mbps} de {fila.plan_mbps} Mbps)")
    return "; ".join(m)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--umbral", type=float, default=UMBRAL_POTENCIA_DBM)
    args = ap.parse_args()
    pd.set_option("display.width", 160)
    pd.set_option("display.max_colwidth", 90)

    m = leer("mediciones.csv").merge(leer("ordenes.csv")[["orden", "tipo", "casa", "tecnico", "nap"]], on="orden")
    m = m.merge(leer("tecnicos.csv")[["id", "nombre"]].rename(columns={"id": "tecnico"}), on="tecnico")
    m["motivo"] = m.apply(motivos, axis=1, umbral=args.umbral)
    m["pasa_potencia"] = m.potencia_dbm.between(args.umbral, -8)
    m["pasa_velocidad"] = m.velocidad_mbps >= VELOCIDAD_MINIMA * m.plan_mbps

    fuera = m[m.motivo != ""]
    print(f"{len(m)} instalaciones y traslados con medición de cierre; {len(fuera)} fuera de umbral "
          f"(potencia mínima {args.umbral} dBm, velocidad mínima {VELOCIDAD_MINIMA:.0%} del plan).\n")
    print(fuera[["orden", "casa", "nombre", "potencia_dbm", "velocidad_mbps", "plan_mbps", "medio", "motivo"]]
          .to_string(index=False), "\n")

    wifi = m[m.pasa_potencia & ~m.pasa_velocidad & (m.medio == "wifi")]
    cable = m[m.pasa_potencia & ~m.pasa_velocidad & (m.medio == "cable")]
    print("Resumen:")
    print(f"  fallan por potencia:                               {int((~m.pasa_potencia).sum())}")
    print(f"  pasan por potencia pero fallan la velocidad por Wi-Fi: {len(wifi)}  (planes: "
          + ", ".join(f"{n} de {p} Mbps" for p, n in wifi.plan_mbps.value_counts().sort_index().items()) + ")")
    print(f"  pasan por potencia y fallan la velocidad por cable:    {len(cable)}")
    print("\nPor técnico (cuántas mide por Wi-Fi y cuántas quedan fuera de umbral):")
    t = m.groupby("nombre").agg(mediciones=("orden", "count"), por_wifi=("medio", lambda s: (s == "wifi").sum()),
                                potencia_baja=("pasa_potencia", lambda s: (~s).sum()),
                                velocidad_baja=("pasa_velocidad", lambda s: (~s).sum()))
    print(t.sort_values("potencia_baja", ascending=False).to_string())


if __name__ == "__main__":
    main()
