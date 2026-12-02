"""La API de órdenes de trabajo (capítulo 17): FastAPI + SQLite.

Levantarla (desde la carpeta fsm-ejemplo):
    python -m uvicorn api.app:app --port 8000
y abrir http://127.0.0.1:8000/docs para probarla desde el navegador.

Las reglas:
  - La máquina de estados vive en api/maquina.py: si el salto no está permitido, la API responde 409.
  - Cada cambio guarda un evento (la historia) y, en la misma transacción, los mensajes para el CRM,
    el OSS y el ERP en la bandeja de salida.
  - Idempotencia: si llega dos veces la misma clave (encabezado Idempotency-Key), la segunda vez no se
    crea nada nuevo: se responde lo mismo que la primera, con "repetida": true.
  - Versión: si el cliente manda version_esperada y la orden ya cambió, la API responde 409 (conflicto).
  - Un técnico no puede mover una orden que está asignada a otro (409: la orden fue reasignada).
"""
import json
from datetime import datetime

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from api.db import conectar
from api.maquina import EFECTOS, TransicionProhibida, permitidas, verificar
from modelo.tipos import TIPOS
from modelo.validador import validar_fila

app = FastAPI(title="FSM de ejemplo: órdenes de trabajo de Fibra Ejemplo",
              description="Máquina de estados, historia de eventos, bandeja de salida e idempotencia.")
DEL_TECNICO = {"en_camino", "en_sitio", "completada", "fallida"}


def db():
    con = conectar()
    try:
        yield con
    finally:
        con.close()


def ahora() -> str:
    return datetime.now().isoformat(timespec="seconds")


class OrdenNueva(BaseModel):
    tipo: str
    casa: int | None = None
    nap: str | None = None
    prioridad: str = "normal"
    ventana_inicio: str | None = None
    ventana_fin: str | None = None


class Transicion(BaseModel):
    estado: str
    tecnico: str | None = None
    motivo: str | None = None
    serial_instalado: str | None = None
    serial_retirado: str | None = None
    codigo_causa: str | None = None
    codigo_cierre: str | None = None
    momento_campo: str | None = None
    version_esperada: int | None = None


def leer_orden(con, orden: str) -> dict:
    fila = con.execute("SELECT * FROM ordenes WHERE orden = ?", (orden,)).fetchone()
    if fila is None:
        raise HTTPException(404, detail={"error": "no_existe", "detalle": f"no existe la orden {orden}"})
    return dict(fila)


def error(codigo: int, **contenido):
    return JSONResponse(status_code=codigo, content=contenido)


@app.get("/salud")
def salud():
    return {"ok": True}


@app.post("/ordenes", status_code=201)
def crear_orden(datos: OrdenNueva, con=Depends(db), idempotency_key: str | None = Header(default=None)):
    if idempotency_key:
        previa = con.execute("SELECT * FROM ordenes WHERE clave_idempotencia = ?", (idempotency_key,)).fetchone()
        if previa:
            return JSONResponse(status_code=200, content={**dict(previa), "repetida": True})
    if datos.tipo not in TIPOS:
        return error(422, error="tipo_desconocido", detalle=f"los tipos son: {', '.join(TIPOS)}")
    momento = ahora()
    fila = {**datos.model_dump(), "orden": "nueva", "creada": momento, "habilidad": TIPOS[datos.tipo].habilidad}
    errores = validar_fila({k: "" if v is None else str(v) for k, v in fila.items()})
    if errores:
        return error(422, error="orden_invalida", detalle=errores)
    con.execute("BEGIN IMMEDIATE")
    try:
        cur = con.execute(
            "INSERT INTO ordenes (tipo, casa, nap, prioridad, ventana_inicio, ventana_fin, estado, clave_idempotencia, creada)"
            " VALUES (?, ?, ?, ?, ?, ?, 'creada', ?, ?)",
            (datos.tipo, datos.casa, datos.nap, datos.prioridad, datos.ventana_inicio, datos.ventana_fin,
             idempotency_key, momento))
        orden = f"OT-{50000 + cur.lastrowid}"          # las órdenes de la API empiezan en OT-50001
        con.execute("UPDATE ordenes SET orden = ? WHERE id = ?", (orden, cur.lastrowid))
        con.execute("INSERT INTO eventos (orden, momento, estado) VALUES (?, ?, 'creada')", (orden, momento))
        con.execute("COMMIT")
    except Exception:
        con.execute("ROLLBACK")
        raise
    return {**leer_orden(con, orden), "repetida": False}


@app.get("/ordenes")
def listar(estado: str | None = None, tecnico: str | None = None, con=Depends(db)):
    sql, args = "SELECT * FROM ordenes WHERE 1=1", []
    if estado:
        sql, args = sql + " AND estado = ?", args + [estado]
    if tecnico:
        sql, args = sql + " AND tecnico = ?", args + [tecnico]
    return [dict(f) for f in con.execute(sql + " ORDER BY id", args)]


@app.get("/ordenes/{orden}")
def ver(orden: str, con=Depends(db)):
    return leer_orden(con, orden)


@app.get("/ordenes/{orden}/eventos")
def historia(orden: str, con=Depends(db)):
    leer_orden(con, orden)
    return [dict(f) for f in con.execute(
        "SELECT id, momento, momento_campo, estado_anterior, estado, tecnico, motivo FROM eventos"
        " WHERE orden = ? ORDER BY id", (orden,))]


@app.post("/ordenes/{orden}/transiciones")
def cambiar_estado(orden: str, t: Transicion, con=Depends(db), idempotency_key: str | None = Header(default=None)):
    con.execute("BEGIN IMMEDIATE")            # nadie más escribe mientras decidimos
    try:
        if idempotency_key:
            previa = con.execute("SELECT respuesta FROM eventos WHERE clave_idempotencia = ?",
                                 (idempotency_key,)).fetchone()
            if previa:
                con.execute("COMMIT")
                return {**json.loads(previa["respuesta"]), "repetida": True}
        o = leer_orden(con, orden)
        if t.version_esperada is not None and t.version_esperada != o["version"]:
            con.execute("ROLLBACK")
            return error(409, error="conflicto_de_version", detalle="la orden cambió desde que la leíste",
                         version_actual=o["version"], estado_actual=o["estado"])
        if t.estado in DEL_TECNICO and t.tecnico and o["tecnico"] and t.tecnico != o["tecnico"]:
            con.execute("ROLLBACK")
            return error(409, error="orden_reasignada", detalle=f"la orden está asignada a {o['tecnico']}",
                         estado_actual=o["estado"], tecnico_actual=o["tecnico"])
        try:
            verificar(o["estado"], t.estado, t.motivo)
        except TransicionProhibida as e:
            con.execute("ROLLBACK")
            return error(409, error="transicion_prohibida", detalle=str(e), estado_actual=o["estado"],
                         permitidas=permitidas(o["estado"]))
        except ValueError as e:
            con.execute("ROLLBACK")
            return error(422, error="dato_faltante", detalle=str(e))
        if t.estado == "asignada" and not t.tecnico:
            con.execute("ROLLBACK")
            return error(422, error="dato_faltante", detalle="para asignar hace falta el técnico")

        cambios = {k: v for k, v in t.model_dump().items()
                   if k in ("serial_instalado", "serial_retirado", "codigo_causa", "codigo_cierre") and v}
        if t.estado == "asignada":
            cambios["tecnico"] = t.tecnico
        if t.estado == "completada":                    # guardas al cerrar: las mismas del capítulo 02
            faltan = [c for c in TIPOS[o["tipo"]].al_cerrar if not (cambios.get(c) or o.get(c))]
            if faltan:
                con.execute("ROLLBACK")
                return error(422, error="dato_faltante",
                             detalle=f"para cerrar una orden de {o['tipo']} falta: {', '.join(faltan)}")
            cambios.setdefault("codigo_cierre", "COMPLETADA")
        if t.estado == "cancelada":
            cambios.setdefault("codigo_cierre", t.motivo)

        momento = ahora()
        sets = ", ".join(f"{k} = ?" for k in cambios)
        con.execute(f"UPDATE ordenes SET estado = ?, version = version + 1{', ' + sets if sets else ''} WHERE orden = ?",
                    (t.estado, *cambios.values(), orden))
        cur = con.execute(
            "INSERT INTO eventos (orden, momento, momento_campo, estado_anterior, estado, tecnico, motivo, clave_idempotencia)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (orden, momento, t.momento_campo, o["estado"], t.estado, t.tecnico or o["tecnico"], t.motivo, idempotency_key))
        evento = cur.lastrowid
        for destino, tipo in EFECTOS.get(t.estado, []):     # bandeja de salida: misma transacción
            carga = json.dumps({"orden": orden, "estado": t.estado, "tecnico": t.tecnico or o["tecnico"],
                                "momento": momento, **cambios}, ensure_ascii=False)
            con.execute("INSERT INTO bandeja (evento, destino, tipo, carga, creado) VALUES (?, ?, ?, ?, ?)",
                        (evento, destino, tipo, carga, momento))
        respuesta = {**leer_orden(con, orden), "evento": evento}
        con.execute("UPDATE eventos SET respuesta = ? WHERE id = ?", (json.dumps(respuesta, ensure_ascii=False), evento))
        con.execute("COMMIT")
    except HTTPException:
        con.execute("ROLLBACK")
        raise
    return {**respuesta, "repetida": False}


@app.get("/bandeja")
def ver_bandeja(pendientes: bool = True, con=Depends(db)):
    sql = "SELECT * FROM bandeja" + (" WHERE publicado IS NULL" if pendientes else "") + " ORDER BY id"
    return [dict(f) for f in con.execute(sql)]


@app.post("/bandeja/publicar")
def publicar(maximo: int = 100, con=Depends(db)):
    """Simula el publicador: toma los mensajes pendientes, los «envía» a la cola y los marca."""
    con.execute("BEGIN IMMEDIATE")
    filas = [dict(f) for f in con.execute("SELECT * FROM bandeja WHERE publicado IS NULL ORDER BY id LIMIT ?", (maximo,))]
    momento = ahora()
    con.executemany("UPDATE bandeja SET publicado = ? WHERE id = ?", [(momento, f["id"]) for f in filas])
    con.execute("COMMIT")
    return {"publicados": len(filas), "mensajes": filas}
