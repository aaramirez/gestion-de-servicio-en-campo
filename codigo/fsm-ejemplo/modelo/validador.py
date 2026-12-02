"""El validador de órdenes (capítulo 02): recibe una fila de un CSV y dice qué tiene mal.

Comprueba, en este orden: que el tipo exista, que la prioridad y la habilidad sean las del tipo, que
estén los campos obligatorios del tipo (y los de cierre si la orden terminó completada), que la
ventana tenga sentido y que los seriales tengan el formato EJMP + 8 hexadecimales.
"""
import csv
import re
from datetime import datetime
from pathlib import Path

from api.maquina import ESTADOS
from modelo.tipos import PRIORIDADES, TIPOS, Orden

SERIAL = re.compile(r"^EJMP[0-9A-F]{8}$")
NAP = re.compile(r"^NAP-ACA-\d{2}$")


def _texto(v):
    v = (v or "").strip()
    return v or None


def _fecha(fila, campo, errores):
    v = _texto(fila.get(campo))
    if v is None:
        return None
    try:
        return datetime.fromisoformat(v)
    except ValueError:
        errores.append(f"{campo} no es una fecha válida: '{v}'")
        return None


def desde_fila(fila: dict) -> tuple[Orden | None, list[str]]:
    """Convierte una fila (todos los valores son texto) en la dataclass de su tipo."""
    errores: list[str] = []
    tipo = _texto(fila.get("tipo"))
    if tipo not in TIPOS:
        return None, [f"tipo desconocido: '{tipo}' (los tipos son: {', '.join(TIPOS)})"]
    clase = TIPOS[tipo]
    casa = _texto(fila.get("casa"))
    if casa is not None:
        try:
            casa = int(float(casa))
            if not 1 <= casa <= 512:
                errores.append(f"la casa {casa} no existe en Las Acacias (van de 1 a 512)")
        except ValueError:
            errores.append(f"casa no es un número: '{casa}'")
            casa = None
    orden = clase(
        orden=_texto(fila.get("orden")) or "(sin número)",
        creada=_fecha(fila, "creada", errores),
        prioridad=_texto(fila.get("prioridad")),
        casa=casa,
        nap=_texto(fila.get("nap")),
        ventana_inicio=_fecha(fila, "ventana_inicio", errores),
        ventana_fin=_fecha(fila, "ventana_fin", errores),
        tecnico=_texto(fila.get("tecnico")),
        estado_final=_texto(fila.get("estado_final")),
        codigo_cierre=_texto(fila.get("codigo_cierre")),
        codigo_causa=_texto(fila.get("codigo_causa")),
        serial_instalado=_texto(fila.get("serial_instalado")),
        serial_retirado=_texto(fila.get("serial_retirado")),
        modelo_ont=_texto(fila.get("modelo_ont")),
    )
    return orden, errores


def validar_fila(fila: dict) -> list[str]:
    """Devuelve la lista de errores de la fila (vacía si la orden está bien)."""
    orden, errores = desde_fila(fila)
    if orden is None:
        return errores
    if orden.creada is None:
        errores.append("falta creada (la fecha en que se creó la orden)")
    if orden.prioridad not in PRIORIDADES:
        errores.append(f"prioridad inválida: '{orden.prioridad}' (vale: {', '.join(PRIORIDADES)})")
    habilidad = _texto(fila.get("habilidad"))
    if habilidad != orden.habilidad:
        errores.append(f"habilidad '{habilidad}' no corresponde: una orden de {orden.tipo} pide '{orden.habilidad}'")
    if orden.estado_final is not None and orden.estado_final not in ESTADOS:
        errores.append(f"estado_final desconocido: '{orden.estado_final}'")
    for campo in orden.faltantes():
        cuando = "al cerrar" if campo in orden.al_cerrar else "siempre"
        errores.append(f"falta {campo} (obligatorio {cuando} en una orden de {orden.tipo})")
    if orden.ventana_inicio and orden.ventana_fin:
        if orden.ventana_fin <= orden.ventana_inicio:
            errores.append("la ventana termina antes de empezar")
        if orden.creada and orden.ventana_fin <= orden.creada:
            errores.append("la ventana de cita es anterior a la creación de la orden")
    for campo in ("serial_instalado", "serial_retirado"):
        v = getattr(orden, campo)
        if v and not SERIAL.match(v):
            errores.append(f"{campo} con formato inválido: '{v}' (debe ser EJMP + 8 hexadecimales)")
    if orden.nap and not NAP.match(orden.nap):
        errores.append(f"nap con formato inválido: '{orden.nap}'")
    if orden.estado_final in ("completada", "cancelada") and not orden.codigo_cierre:
        errores.append("falta codigo_cierre (toda orden terminada lleva su código de cierre)")
    return errores


def validar_archivo(ruta: str | Path) -> list[tuple[str, list[str]]]:
    """Valida un CSV completo. Devuelve [(orden, errores)] solo de las órdenes rechazadas."""
    rechazadas = []
    with open(ruta, encoding="utf-8", newline="") as f:
        for fila in csv.DictReader(f):
            errores = validar_fila(fila)
            if errores:
                rechazadas.append((fila.get("orden") or "(sin número)", errores))
    return rechazadas
