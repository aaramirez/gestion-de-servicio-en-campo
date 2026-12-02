"""Capítulo 09: concilia el stock teórico de tres camionetas con el conteo físico del 30 de noviembre.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap09.conciliar

Stock teórico = cargas - consumos + retiros (las ONT retiradas viajan en la camioneta hasta el conteo).
  - Los equipos con serial (ONT) se concilian serial por serial.
  - Los materiales a granel (conectores, cable, rosetas, grapas) se concilian por cantidad.
Después se clasifica cada diferencia de serial:
  - «consumido sin cargar»: la orden dice que se instaló un serial que nunca subió a la camioneta.
  - «falta en la camioneta»: se cargó, nadie registró que se usara y no está en el conteo.
  - «sobra en la camioneta»: está en el conteo y el sistema no sabe que está ahí.
  - Si un «consumido sin cargar» y un «falta» del mismo técnico tienen los mismos caracteres en otro
    orden, casi seguro es un serial mal tecleado (como la casa 231: EJMP0002E531 contra EJMP0002E351).
"""
import pandas as pd

from comun import leer


def teorico():
    cargas = leer("cargas.csv").assign(signo=1)
    consumos = leer("consumos.csv")
    consumos["signo"] = consumos.movimiento.map({"consumo": -1, "retiro": 1})
    mov = pd.concat([cargas, consumos], ignore_index=True)
    mov["delta"] = mov.cantidad * mov.signo
    mov["serial"] = mov.serial.fillna("")
    return mov.groupby(["tecnico", "material", "serial"]).delta.sum().rename("teorico")


def clasificar(seriales):
    """Pone nombre a cada diferencia de serial y busca los pares mal tecleados."""
    seriales = seriales.copy()
    seriales["tipo"] = ""
    seriales.loc[seriales.teorico < 0, "tipo"] = "consumido sin cargar"
    seriales.loc[(seriales.teorico > 0) & (seriales.contado == 0), "tipo"] = "falta en la camioneta"
    seriales.loc[(seriales.teorico <= 0) & (seriales.contado > 0), "tipo"] = "sobra en la camioneta"
    seriales["posible_error_de_tecleo"] = ""
    for tec, grupo in seriales.groupby("tecnico"):
        sin_cargar = grupo[grupo.tipo == "consumido sin cargar"].serial
        faltan = grupo[grupo.tipo == "falta en la camioneta"].serial
        for a in sin_cargar:
            for b in faltan:
                if sorted(a) == sorted(b) and sum(x != y for x, y in zip(a, b)) == 2:
                    seriales.loc[seriales.serial == a, "posible_error_de_tecleo"] = f"tecleó {a} en vez de {b}"
                    seriales.loc[seriales.serial == b, "posible_error_de_tecleo"] = f"instalada como {a}"
    return seriales


def main():
    pd.set_option("display.width", 160)
    tecnicos = leer("tecnicos.csv").set_index("id").nombre
    conteo = leer("conteo.csv")
    conteo["serial"] = conteo.serial.fillna("")
    contado = conteo.groupby(["tecnico", "material", "serial"]).cantidad.sum().rename("contado")
    t = pd.concat([teorico(), contado], axis=1).fillna(0).astype(int).reset_index()
    t["diferencia"] = t.contado - t.teorico
    t["nombre"] = t.tecnico.map(tecnicos)

    granel = t[t.serial == ""]
    print("=== Materiales a granel: teórico contra contado ===")
    print(granel.pivot_table(index="material", columns="nombre", values="diferencia", aggfunc="sum").to_string())
    print("(diferencia = contado - teórico; negativo = falta)\n")

    seriales = clasificar(t[(t.serial != "") & (t.diferencia != 0)])
    print("=== ONT con diferencia (serial por serial) ===")
    print(seriales[["nombre", "serial", "teorico", "contado", "tipo", "posible_error_de_tecleo"]].to_string(index=False), "\n")

    print("=== Qué diferencia se repite y en quién ===")
    resumen = seriales.assign(tipo=seriales.tipo.where(seriales.posible_error_de_tecleo == "", "serial mal tecleado"))
    resumen = resumen.drop_duplicates(["nombre", "tipo", "posible_error_de_tecleo"])
    resumen = resumen[~resumen.posible_error_de_tecleo.str.startswith("instalada")]
    print(resumen.groupby(["nombre", "tipo"]).size().rename("veces").to_string())
    print(f"\nONT en las tres camionetas según el conteo: {int(t[(t.serial != '') & (t.contado > 0)].contado.sum())}")


if __name__ == "__main__":
    main()
