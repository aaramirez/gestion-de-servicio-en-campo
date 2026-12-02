"""La máquina de estados de la orden de trabajo (capítulos 03 y 17).

Las reglas viven aquí y en ningún otro lugar: la API las usa para aceptar o rechazar cada cambio,
y el generador de datos las usa para comprobar que cada historia de datos/eventos.csv es posible.
"""

ESTADOS = ("creada", "agendada", "asignada", "en_camino", "en_sitio",
           "completada", "fallida", "cancelada", "suspendida")

# De cada estado, a cuáles se puede pasar. Pasar al mismo estado tiene sentido en dos casos:
# agendada -> agendada es reprogramar la cita y asignada -> asignada es reasignar a otro técnico.
TRANSICIONES = {
    "creada":     {"agendada", "cancelada"},
    "agendada":   {"agendada", "asignada", "cancelada", "suspendida"},
    "asignada":   {"asignada", "en_camino", "agendada", "cancelada", "suspendida"},
    "en_camino":  {"en_sitio", "asignada", "suspendida"},   # asignada: no llegó y vuelve a la cola
    "en_sitio":   {"completada", "fallida", "suspendida"},
    "suspendida": {"agendada", "cancelada"},                 # esperando material, cliente u otra área
    "fallida":    {"agendada", "cancelada"},                 # fallida no es el final: se vuelve a agendar
    "completada": set(),
    "cancelada":  set(),
}
TERMINALES = {"completada", "cancelada"}

# Estos estados no se aceptan sin un motivo (fallida no es cancelada: el motivo importa).
PIDEN_MOTIVO = {"fallida", "cancelada", "suspendida"}

# Quién mueve normalmente cada estado (para leer, no se verifica).
QUIEN_MUEVE = {
    "creada": "sistema (llega del CRM, del OSS o del NMS)",
    "agendada": "sistema o agente (la cita)",
    "asignada": "despachador",
    "en_camino": "técnico",
    "en_sitio": "técnico",
    "completada": "técnico",
    "fallida": "técnico",
    "suspendida": "técnico o despachador",
    "cancelada": "agente o sistema",
}

# Lo que dispara cada cambio de estado: (sistema destino, tipo de mensaje). Van a la bandeja de salida.
EFECTOS = {
    "agendada": [("crm", "cita_confirmada")],
    "asignada": [],
    "en_camino": [("crm", "tecnico_en_camino")],
    "en_sitio": [],
    "completada": [("crm", "orden_completada"), ("oss", "resultado_de_campo"),
                   ("erp", "consumo_de_materiales")],
    "fallida": [("crm", "visita_fallida")],
    "suspendida": [("crm", "orden_suspendida")],
    "cancelada": [("crm", "orden_cancelada")],
}


class TransicionProhibida(Exception):
    def __init__(self, actual: str, nuevo: str):
        self.actual, self.nuevo = actual, nuevo
        permitidas = ", ".join(sorted(TRANSICIONES.get(actual, ()))) or "ninguna (estado final)"
        super().__init__(f"no se puede pasar de '{actual}' a '{nuevo}'; desde '{actual}' se puede ir a: {permitidas}")


def permitidas(actual: str) -> list[str]:
    return sorted(TRANSICIONES.get(actual, ()))


def verificar(actual: str | None, nuevo: str, motivo: str | None = None) -> None:
    """Lanza TransicionProhibida o ValueError si el cambio no vale. actual=None es una orden nueva."""
    if nuevo not in ESTADOS:
        raise ValueError(f"estado desconocido: '{nuevo}'")
    if actual is None:
        if nuevo != "creada":
            raise TransicionProhibida("(nueva)", nuevo)
        return
    if nuevo not in TRANSICIONES[actual]:
        raise TransicionProhibida(actual, nuevo)
    if nuevo in PIDEN_MOTIVO and not motivo:
        raise ValueError(f"para pasar a '{nuevo}' hace falta un motivo")


def verificar_historia(estados: list[str], motivos: list[str | None] | None = None) -> None:
    """Comprueba una historia completa, del primer evento al último."""
    motivos = motivos or [None] * len(estados)
    actual = None
    for nuevo, motivo in zip(estados, motivos):
        verificar(actual, nuevo, motivo if nuevo in PIDEN_MOTIVO else None)
        actual = nuevo
