"""Capítulo 02: valida un archivo de órdenes con las dataclasses de modelo/.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap02.validar                       (valida cap02/ordenes_para_validar.csv)
    python -m cap02.validar datos/ordenes.csv     (las 600 órdenes del generador: todas pasan)
    python -m cap02.validar --tipos               (muestra la plantilla de cada tipo de orden)
"""
import argparse
import csv
from pathlib import Path

import comun  # noqa: F401  (acentos bien en cualquier terminal)
from modelo.tipos import TIPOS
from modelo.validador import validar_archivo

AQUI = Path(__file__).resolve().parent


def mostrar_tipos():
    print(f"{'tipo':<17} {'habilidad':<15} {'min':>4}  {'obligatorios':<33} {'al cerrar':<34} paga")
    for t in TIPOS.values():
        print(f"{t.tipo:<17} {t.habilidad:<15} {t.duracion_min:>4}  {', '.join(t.obligatorios):<33} "
              f"{', '.join(t.al_cerrar) or '-':<34} {t.paga}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("archivo", nargs="?", default=str(AQUI / "ordenes_para_validar.csv"))
    ap.add_argument("--tipos", action="store_true", help="muestra la plantilla de cada tipo")
    args = ap.parse_args()
    if args.tipos:
        mostrar_tipos()
        return
    with open(args.archivo, encoding="utf-8", newline="") as f:
        total = sum(1 for _ in csv.DictReader(f))
    rechazadas = validar_archivo(args.archivo)
    print(f"{args.archivo}: {total} órdenes, {total - len(rechazadas)} aceptadas, {len(rechazadas)} rechazadas\n")
    for orden, errores in rechazadas:
        print(f"{orden}:")
        for e in errores:
            print(f"   - {e}")


if __name__ == "__main__":
    main()
