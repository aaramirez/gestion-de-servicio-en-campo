"""Los tipos de orden de trabajo de Fibra Ejemplo (capítulo 02).

Cada tipo es una plantilla: qué datos pide al crearla, qué datos pide al cerrarla, qué habilidad
exige, cuánto dura en promedio y quién paga. Los datos comunes viven en la clase base `Orden`; cada
tipo los hereda y cambia solo sus atributos de clase (`ClassVar`), que no son columnas de la orden
sino reglas del tipo.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import ClassVar, Optional

PRIORIDADES = ("urgente", "alta", "normal", "baja")


@dataclass
class Orden:
    # Datos de la orden (las columnas de datos/ordenes.csv)
    orden: str
    creada: datetime
    prioridad: str
    casa: Optional[int] = None
    nap: Optional[str] = None
    ventana_inicio: Optional[datetime] = None
    ventana_fin: Optional[datetime] = None
    tecnico: Optional[str] = None
    estado_final: Optional[str] = None
    codigo_cierre: Optional[str] = None
    codigo_causa: Optional[str] = None
    serial_instalado: Optional[str] = None
    serial_retirado: Optional[str] = None
    modelo_ont: Optional[str] = None

    # Reglas del tipo (iguales para todas las órdenes del mismo tipo)
    tipo: ClassVar[str] = ""
    descripcion: ClassVar[str] = ""
    habilidad: ClassVar[str] = ""
    duracion_min: ClassVar[int] = 0
    paga: ClassVar[str] = ""
    obligatorios: ClassVar[tuple] = ("casa", "ventana_inicio", "ventana_fin")
    al_cerrar: ClassVar[tuple] = ()   # obligatorios cuando la orden termina completada

    def faltantes(self) -> list[str]:
        """Los campos obligatorios que están vacíos, según el estado de la orden."""
        campos = list(self.obligatorios)
        if self.estado_final == "completada":
            campos += list(self.al_cerrar)
        return [c for c in campos if getattr(self, c) in (None, "")]


@dataclass
class Instalacion(Orden):
    tipo: ClassVar[str] = "instalacion"
    descripcion: ClassVar[str] = "La primera visita: fibra, roseta, ONT y Wi-Fi"
    habilidad: ClassVar[str] = "instalacion"
    duracion_min: ClassVar[int] = 90
    paga: ClassVar[str] = "cliente (cargo de instalación)"
    al_cerrar: ClassVar[tuple] = ("serial_instalado",)


@dataclass
class Reparacion(Orden):
    tipo: ClassVar[str] = "reparacion"
    descripcion: ClassVar[str] = "Avería reportada por el cliente"
    habilidad: ClassVar[str] = "reparacion"
    duracion_min: ClassVar[int] = 45
    paga: ClassVar[str] = "operador"
    al_cerrar: ClassVar[tuple] = ("codigo_causa",)


@dataclass
class Garantia(Orden):
    tipo: ClassVar[str] = "garantia"
    descripcion: ClassVar[str] = "Reparación dentro de los 30 días de la instalación"
    habilidad: ClassVar[str] = "reparacion"
    duracion_min: ClassVar[int] = 45
    paga: ClassVar[str] = "el responsable: contratista que instaló o fabricante"
    al_cerrar: ClassVar[tuple] = ("codigo_causa",)


@dataclass
class Traslado(Orden):
    tipo: ClassVar[str] = "traslado"
    descripcion: ClassVar[str] = "El cliente se muda: la misma ONT en la casa nueva"
    habilidad: ClassVar[str] = "instalacion"
    duracion_min: ClassVar[int] = 90
    paga: ClassVar[str] = "cliente"
    al_cerrar: ClassVar[tuple] = ("serial_instalado",)


@dataclass
class CambioEquipo(Orden):
    tipo: ClassVar[str] = "cambio_equipo"
    descripcion: ClassVar[str] = "Se cambia la ONT por otra"
    habilidad: ClassVar[str] = "reparacion"
    duracion_min: ClassVar[int] = 30
    paga: ClassVar[str] = "operador"
    al_cerrar: ClassVar[tuple] = ("serial_instalado", "serial_retirado")


@dataclass
class CambioPlan(Orden):
    tipo: ClassVar[str] = "cambio_plan"
    descripcion: ClassVar[str] = "Cambio de plan que necesita una visita (Wi-Fi, cableado)"
    habilidad: ClassVar[str] = "instalacion"
    duracion_min: ClassVar[int] = 30
    paga: ClassVar[str] = "cliente"


@dataclass
class Preventivo(Orden):
    tipo: ClassVar[str] = "preventivo"
    descripcion: ClassVar[str] = "Mantenimiento de la planta externa: nadie llamó"
    habilidad: ClassVar[str] = "planta_externa"
    duracion_min: ClassVar[int] = 60
    paga: ClassVar[str] = "operador"
    obligatorios: ClassVar[tuple] = ("nap",)          # no hay cliente ni ventana de cita


@dataclass
class Retiro(Orden):
    tipo: ClassVar[str] = "retiro"
    descripcion: ClassVar[str] = "Recuperar la ONT de un cliente que se dio de baja"
    habilidad: ClassVar[str] = "retiro"
    duracion_min: ClassVar[int] = 20
    paga: ClassVar[str] = "operador"
    al_cerrar: ClassVar[tuple] = ("serial_retirado",)


@dataclass
class VisitaComercial(Orden):
    tipo: ClassVar[str] = "visita_comercial"
    descripcion: ClassVar[str] = "Mirar la casa antes de vender (factibilidad)"
    habilidad: ClassVar[str] = "factibilidad"
    duracion_min: ClassVar[int] = 30
    paga: ClassVar[str] = "operador (comercial)"


TIPOS: dict[str, type[Orden]] = {c.tipo: c for c in (
    Instalacion, Reparacion, Garantia, Traslado, CambioEquipo, CambioPlan,
    Preventivo, Retiro, VisitaComercial)}

HABILIDADES = sorted({c.habilidad for c in TIPOS.values()})
