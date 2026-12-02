"""La base de datos de la API: SQLite, un archivo, sin instalar ningún servidor.

Tres tablas:
  - ordenes: el estado actual de cada orden (y su versión, que sube con cada cambio).
  - eventos: la historia completa: cada cambio de estado queda guardado, nunca se borra.
  - bandeja:  la bandeja de salida (outbox). Cada evento que otro sistema tiene que conocer se guarda
              aquí EN LA MISMA TRANSACCIÓN que el cambio de estado; un publicador lo envía después.
              Si la cola de mensajes está caída, el mensaje espera en la bandeja: no se pierde.

El archivo es fsm.db en la carpeta desde donde se corre, o el que diga la variable FSM_DB.
"""
import os
import sqlite3

ESQUEMA = """
CREATE TABLE IF NOT EXISTS ordenes (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    orden              TEXT UNIQUE,
    tipo               TEXT NOT NULL,
    casa               INTEGER,
    nap                TEXT,
    prioridad          TEXT NOT NULL,
    ventana_inicio     TEXT,
    ventana_fin        TEXT,
    tecnico            TEXT,
    estado             TEXT NOT NULL,
    version            INTEGER NOT NULL DEFAULT 1,
    serial_instalado   TEXT,
    serial_retirado    TEXT,
    codigo_cierre      TEXT,
    codigo_causa       TEXT,
    clave_idempotencia TEXT UNIQUE,
    creada             TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS eventos (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    orden              TEXT NOT NULL REFERENCES ordenes(orden),
    momento            TEXT NOT NULL,          -- hora del servidor (cuando llegó)
    momento_campo      TEXT,                   -- hora del teléfono (cuando pasó de verdad)
    estado_anterior    TEXT,
    estado             TEXT NOT NULL,
    tecnico            TEXT,
    motivo             TEXT,
    clave_idempotencia TEXT UNIQUE,
    respuesta          TEXT                    -- lo que se respondió, para repetirlo si llega dos veces
);
CREATE TABLE IF NOT EXISTS bandeja (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    evento    INTEGER NOT NULL REFERENCES eventos(id),
    destino   TEXT NOT NULL,                   -- crm, oss, erp
    tipo      TEXT NOT NULL,                   -- tecnico_en_camino, orden_completada...
    carga     TEXT NOT NULL,                   -- el mensaje en JSON
    creado    TEXT NOT NULL,
    publicado TEXT                             -- vacío mientras no se envió
);
"""


def ruta() -> str:
    return os.environ.get("FSM_DB", "fsm.db")


def conectar(archivo: str | None = None) -> sqlite3.Connection:
    con = sqlite3.connect(archivo or ruta(), timeout=15, check_same_thread=False, isolation_level=None)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA foreign_keys=ON")
    con.executescript(ESQUEMA)
    return con
