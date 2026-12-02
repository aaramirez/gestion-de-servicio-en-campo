"""Capítulo 12: las reglas de garantía de Fibra Ejemplo y su aplicación a las reparaciones de noviembre.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap12.garantias                 (aplica las reglas a los datos)
    python -m pytest cap12 -q                 (prueba las reglas con casos límite)

Las reglas:
  1. Garantía de mano de obra: 30 días corridos desde la fecha de instalación, si la causa es de la
     instalación (INST-*). Paga quien instaló: el contratista, o el operador si fue una cuadrilla propia.
  2. Garantía del equipo: 365 días desde la instalación, si la causa es del equipo (EQUIPO-*). Paga el
     fabricante: la ONT vuelve por RMA.
  3. Sin garantía: daño en la casa del cliente (CASA-*), la red (RED-*) o sin falla encontrada.
  4. Se cuentan días de calendario, sin horas: el día de la instalación es el día 0 y el último día del
     plazo todavía está cubierto (el día 30 sí, el 31 no).
  5. Si falta la fecha de instalación, no se puede probar nada: paga el operador.
"""
from dataclasses import dataclass
from datetime import date

PLAZO_MANO_DE_OBRA = 30
PLAZO_EQUIPO = 365
OPERADOR = "Fibra Ejemplo"


@dataclass(frozen=True)
class Decision:
    garantia: str | None      # "mano_de_obra", "equipo" o None
    paga: str                 # quién asume el costo de la visita
    motivo: str


def decidir(instalada: date | None, falla: date, causa: str | None, empresa_instalador: str | None) -> Decision:
    """Decide la garantía de una reparación. `falla` es el día en que se abrió la reparación."""
    causa = causa or ""
    if instalada is None:
        return Decision(None, OPERADOR, "sin fecha de instalación: no se puede probar la garantía")
    dias = (falla - instalada).days
    if dias < 0:
        raise ValueError(f"la falla ({falla}) es anterior a la instalación ({instalada})")
    if causa.startswith("EQUIPO-"):
        if dias <= PLAZO_EQUIPO:
            return Decision("equipo", "fabricante (RMA)", f"falla del equipo al día {dias} de {PLAZO_EQUIPO}")
        return Decision(None, OPERADOR, f"equipo fuera de garantía (día {dias})")
    if causa.startswith("INST-"):
        if dias <= PLAZO_MANO_DE_OBRA:
            if empresa_instalador and empresa_instalador != OPERADOR:
                return Decision("mano_de_obra", empresa_instalador, f"falla de instalación al día {dias}: paga el contratista")
            return Decision("mano_de_obra", OPERADOR, f"falla de instalación al día {dias}: cuadrilla propia")
        return Decision(None, OPERADOR, f"mano de obra fuera de garantía (día {dias})")
    if causa.startswith("CASA-"):
        return Decision(None, "cliente", "daño en la casa del cliente: no hay garantía")
    return Decision(None, OPERADOR, f"causa {causa or 'sin código'}: no la cubre ninguna garantía")


def main():
    import pandas as pd

    from cap13.reincidencias import preparar
    from comun import leer

    pd.set_option("display.width", 150)
    o = preparar()
    casas = leer("casas.csv").set_index("casa")
    empresa = leer("tecnicos.csv").set_index("id").empresa
    instalaciones = o[o.tipo.isin(["instalacion", "traslado"]) & (o.estado_final == "completada")]
    rep = o[o.tipo.isin(["reparacion", "garantia"]) & (o.estado_final == "completada")
            & (o.creada >= "2026-11-01")].copy()

    filas = []
    for r in rep.itertuples():
        previas = instalaciones[(instalaciones.casa == r.casa) & (instalaciones.cierre < r.creada)]
        if len(previas):
            ult = previas.sort_values("cierre").iloc[-1]
            instalada, instalo = ult.cierre.date(), ult.tecnico
        elif pd.notna(casas.loc[r.casa, "instalada"]):
            instalada, instalo = casas.loc[r.casa, "instalada"].date(), casas.loc[r.casa, "instalo"]
        else:
            instalada, instalo = None, None
        d = decidir(instalada, r.creada.date(), r.codigo_causa, empresa.get(instalo))
        dias = (r.creada.date() - instalada).days if instalada else None
        filas.append(dict(orden=r.orden, tipo=r.tipo, casa=r.casa, causa=r.codigo_causa, dias=dias,
                          garantia=d.garantia or "-", paga=d.paga))
    t = pd.DataFrame(filas)
    print(f"{len(t)} reparaciones completadas abiertas en noviembre.\n")
    print("Quién paga cada visita:")
    print(t.groupby(["garantia", "paga"]).size().rename("visitas").to_string(), "\n")
    print("Cómo se abrió la orden contra lo que dicen las reglas:")
    print(pd.crosstab(t.tipo, t.garantia).to_string(), "\n")
    borde = t[t.dias.between(PLAZO_MANO_DE_OBRA - 2, PLAZO_MANO_DE_OBRA + 2) & t.causa.str.startswith("INST-")]
    print("Casos cerca del vencimiento de la mano de obra (días 28 a 32):")
    print(borde.to_string(index=False) if len(borde) else "  ninguno")


if __name__ == "__main__":
    main()
