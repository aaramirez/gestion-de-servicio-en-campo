"""Lo que comparten todas las prácticas: dónde están los datos, cómo se leen y cómo es Las Acacias.

Las Acacias es una grilla de 32 manzanas (4 filas de 8) con 16 casas cada una: 8 casas miran a la
calle de arriba y 8 a la de abajo. Las coordenadas son ficticias: el barrio está dibujado cerca de
la latitud 0 y la longitud 0, en medio del mar, a propósito. Un grado mide unos 111 320 metros.
"""
import sys
from datetime import date, datetime, time
from pathlib import Path

# Que los acentos se vean bien también en Git Bash, en VS Code o al guardar la salida en un archivo.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

RAIZ = Path(__file__).resolve().parent
DATOS = RAIZ / "datos"

# El umbral de aceptación de Fibra Ejemplo: -24 dBm medidos en la roseta.
UMBRAL_POTENCIA_DBM = -24.0
# Una prueba de velocidad pasa si llega al 90 % del plan.
VELOCIDAD_MINIMA = 0.90

# --- La grilla del barrio -------------------------------------------------------------------
METROS_POR_GRADO = 111_320
LAT0, LON0 = 0.0100, 0.0200          # esquina suroeste del barrio (ficticia)
ANCHO_MANZANA, ALTO_MANZANA, CALLE = 120, 60, 15   # metros
CALLES = ["Las Acacias", "Los Sauces", "Los Cedros", "Los Laureles", "Los Olmos"]  # de norte a sur
FILAS, COLUMNAS = 4, 8


def manzana_de(casa: int) -> int:
    """La casa 214 está en la manzana 14: 16 casas por manzana."""
    return (casa - 1) // 16 + 1


def nap_de(manzana: int) -> str:
    """Cada manzana tiene su caja NAP: NAP-ACA-07 es la de la manzana 7."""
    return f"NAP-ACA-{manzana:02d}"


def zona_de(manzana: int) -> str:
    """Dos zonas de despacho: ACA-1 (manzanas 1 a 16, al norte) y ACA-2 (17 a 32, al sur)."""
    return "ACA-1" if manzana <= 16 else "ACA-2"


def _xy_manzana(manzana: int):
    """Esquina suroeste de la manzana, en metros desde la esquina suroeste del barrio."""
    fila, col = divmod(manzana - 1, COLUMNAS)            # fila 0 = la del norte
    x = col * (ANCHO_MANZANA + CALLE) + CALLE
    y = (FILAS - 1 - fila) * (ALTO_MANZANA + CALLE) + CALLE
    return x, y


def xy_casa(casa: int):
    """Posición de la casa en metros (x hacia el este, y hacia el norte)."""
    x0, y0 = _xy_manzana(manzana_de(casa))
    i = (casa - 1) % 16
    lado, k = divmod(i, 8)                                # lado 0 mira al norte, lado 1 al sur
    x = x0 + 7.5 + k * 15
    y = y0 + ALTO_MANZANA - 7.5 if lado == 0 else y0 + 7.5
    return x, y


def calle_de(casa: int) -> str:
    fila = (manzana_de(casa) - 1) // COLUMNAS
    lado = ((casa - 1) % 16) // 8
    return CALLES[fila + lado]


def xy_nap(nap: str):
    """La caja NAP está en el centro de su manzana."""
    x0, y0 = _xy_manzana(int(nap[-2:]))
    return x0 + ANCHO_MANZANA / 2, y0 + ALTO_MANZANA / 2


def a_latlon(x: float, y: float):
    return round(LAT0 + y / METROS_POR_GRADO, 6), round(LON0 + x / METROS_POR_GRADO, 6)


# La central Norte (de donde salen las camionetas) está unos 3 km al norte de la entrada.
CENTRAL_NORTE_XY = (540.0, 4 * (ALTO_MANZANA + CALLE) + 3000.0)
CENTRAL_NORTE = a_latlon(*CENTRAL_NORTE_XY)

# --- Distancias y tiempos --------------------------------------------------------------------
VELOCIDAD_M_POR_MIN = 20_000 / 60     # 20 km/h dentro del barrio
MINUTOS_ESTACIONAR = 3


def metros(lat1, lon1, lat2, lon2) -> float:
    """Distancia «por las calles» (Manhattan): en una grilla no se puede ir en diagonal."""
    return (abs(lat1 - lat2) + abs(lon1 - lon2)) * METROS_POR_GRADO


def minutos_viaje(lat1, lon1, lat2, lon2) -> float:
    m = metros(lat1, lon1, lat2, lon2)
    return 0.0 if m < 1 else m / VELOCIDAD_M_POR_MIN + MINUTOS_ESTACIONAR


# --- Técnicos y turnos -----------------------------------------------------------------------
DIAS = ["lun", "mar", "mie", "jue", "vie", "sab", "dom"]


def leer_turno(turno: str):
    """'lun-vie 08:00-17:00' -> (días de la semana 0..6, hora de entrada, hora de salida)."""
    dias, horas = turno.split()
    d1, d2 = dias.split("-")
    h1, h2 = horas.split("-")
    return (set(range(DIAS.index(d1), DIAS.index(d2) + 1)),
            time.fromisoformat(h1), time.fromisoformat(h2))


def trabaja(turno: str, dia: date) -> bool:
    return dia.weekday() in leer_turno(turno)[0]


# --- Lectura de los CSV ----------------------------------------------------------------------
FECHAS = {
    "ordenes.csv": ["creada", "ventana_inicio", "ventana_fin"],
    "eventos.csv": ["momento"],
    "casas.csv": ["instalada"],
    "cargas.csv": ["fecha"],
    "consumos.csv": ["fecha"],
    "conteo.csv": ["fecha"],
    "auditorias.csv": ["semana"],
}


def leer(nombre: str):
    """Lee un CSV de datos/ con pandas y convierte las columnas de fecha."""
    import pandas as pd
    df = pd.read_csv(DATOS / nombre, dtype={"casa": "Int64"}, keep_default_na=True)
    for col in FECHAS.get(nombre, []):
        df[col] = pd.to_datetime(df[col])
    return df


def tecnicos_por_id():
    t = leer("tecnicos.csv")
    return {fila.id: fila for fila in t.itertuples(index=False)}


def momento(texto: str) -> datetime:
    return datetime.fromisoformat(texto)
