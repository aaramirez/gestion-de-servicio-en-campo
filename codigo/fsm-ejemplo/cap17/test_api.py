"""Pruebas de la API (capítulo 17). Corre con:  python -m pytest cap17 -q

Cada prueba usa una base SQLite nueva en una carpeta temporal: no toca tu fsm.db.
"""
from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from api.app import app

MANANA = (datetime.now() + timedelta(days=1)).replace(hour=8, minute=0, second=0, microsecond=0)
VENTANA = {"ventana_inicio": MANANA.isoformat(timespec="minutes"),
           "ventana_fin": (MANANA + timedelta(hours=3)).isoformat(timespec="minutes")}


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    monkeypatch.setenv("FSM_DB", str(tmp_path / "prueba.db"))
    return TestClient(app)


def nueva(cliente, tipo="instalacion", casa=301, **extra):
    r = cliente.post("/ordenes", json={"tipo": tipo, "casa": casa, **VENTANA, **extra})
    assert r.status_code == 201, r.text
    return r.json()["orden"]


def mover(cliente, orden, estado, **datos):
    return cliente.post(f"/ordenes/{orden}/transiciones", json={"estado": estado, **datos})


def hasta_en_sitio(cliente, orden):
    for estado, datos in [("agendada", {}), ("asignada", {"tecnico": "T02"}), ("en_camino", {"tecnico": "T02"}),
                          ("en_sitio", {"tecnico": "T02"})]:
        assert mover(cliente, orden, estado, **datos).status_code == 200


def test_cerrar_una_orden_que_nunca_paso_por_en_sitio(cliente):
    orden = nueva(cliente)
    mover(cliente, orden, "agendada")
    mover(cliente, orden, "asignada", tecnico="T02")
    r = mover(cliente, orden, "completada", tecnico="T02", serial_instalado="EJMP0004A1C2")
    assert r.status_code == 409
    assert r.json()["error"] == "transicion_prohibida"
    assert r.json()["estado_actual"] == "asignada"
    assert "completada" not in r.json()["permitidas"]


def test_una_orden_cerrada_no_se_mueve_mas(cliente):
    orden = nueva(cliente)
    hasta_en_sitio(cliente, orden)
    assert mover(cliente, orden, "completada", serial_instalado="EJMP0004A1C2").status_code == 200
    assert mover(cliente, orden, "agendada").status_code == 409


def test_sin_serial_no_se_cierra_una_instalacion(cliente):
    orden = nueva(cliente)
    hasta_en_sitio(cliente, orden)
    r = mover(cliente, orden, "completada")
    assert r.status_code == 422
    assert "serial_instalado" in r.json()["detalle"]


def test_fallida_pide_motivo(cliente):
    orden = nueva(cliente)
    hasta_en_sitio(cliente, orden)
    assert mover(cliente, orden, "fallida").status_code == 422
    assert mover(cliente, orden, "fallida", motivo="CLIENTE_AUSENTE").status_code == 200
    assert mover(cliente, orden, "agendada", motivo="NUEVA_VISITA").status_code == 200   # fallida no es el final


def test_la_historia_guarda_cada_cambio(cliente):
    orden = nueva(cliente)
    hasta_en_sitio(cliente, orden)
    mover(cliente, orden, "completada", serial_instalado="EJMP0004A1C2")
    estados = [e["estado"] for e in cliente.get(f"/ordenes/{orden}/eventos").json()]
    assert estados == ["creada", "agendada", "asignada", "en_camino", "en_sitio", "completada"]


def test_la_bandeja_de_salida_tiene_un_mensaje_por_efecto(cliente):
    orden = nueva(cliente)
    hasta_en_sitio(cliente, orden)
    mover(cliente, orden, "completada", serial_instalado="EJMP0004A1C2")
    tipos = [(m["destino"], m["tipo"]) for m in cliente.get("/bandeja").json()]
    assert ("crm", "tecnico_en_camino") in tipos
    assert {("crm", "orden_completada"), ("oss", "resultado_de_campo"), ("erp", "consumo_de_materiales")} <= set(tipos)
    assert cliente.post("/bandeja/publicar").json()["publicados"] == len(tipos)
    assert cliente.get("/bandeja").json() == []


def test_la_misma_orden_enviada_dos_veces_es_una_sola(cliente):
    cuerpo = {"tipo": "reparacion", "casa": 145, "prioridad": "alta", **VENTANA}
    r1 = cliente.post("/ordenes", json=cuerpo, headers={"Idempotency-Key": "crm-caso-4471"})
    r2 = cliente.post("/ordenes", json=cuerpo, headers={"Idempotency-Key": "crm-caso-4471"})
    assert (r1.status_code, r2.status_code) == (201, 200)
    assert r1.json()["orden"] == r2.json()["orden"] and r2.json()["repetida"]
    assert len(cliente.get("/ordenes").json()) == 1


def test_un_cambio_repetido_no_duplica_el_evento(cliente):
    orden = nueva(cliente)
    mover(cliente, orden, "agendada")
    clave = {"Idempotency-Key": "tel-T02-0001"}
    r1 = cliente.post(f"/ordenes/{orden}/transiciones", json={"estado": "asignada", "tecnico": "T02"}, headers=clave)
    r2 = cliente.post(f"/ordenes/{orden}/transiciones", json={"estado": "asignada", "tecnico": "T02"}, headers=clave)
    assert r1.json()["evento"] == r2.json()["evento"] and r2.json()["repetida"]
    assert len(cliente.get(f"/ordenes/{orden}/eventos").json()) == 3


def test_conflicto_de_version(cliente):
    orden = nueva(cliente)
    version = cliente.get(f"/ordenes/{orden}").json()["version"]
    assert mover(cliente, orden, "agendada", version_esperada=version).status_code == 200
    r = mover(cliente, orden, "cancelada", motivo="CANCELADA_CLIENTE", version_esperada=version)
    assert r.status_code == 409 and r.json()["error"] == "conflicto_de_version"


def test_un_tecnico_no_mueve_la_orden_de_otro(cliente):
    orden = nueva(cliente)
    mover(cliente, orden, "agendada")
    mover(cliente, orden, "asignada", tecnico="T02")
    r = mover(cliente, orden, "en_camino", tecnico="T07")
    assert r.status_code == 409 and r.json()["error"] == "orden_reasignada"


def test_orden_invalida_se_rechaza_con_el_validador_del_capitulo_02(cliente):
    r = cliente.post("/ordenes", json={"tipo": "instalacion", **VENTANA})     # sin casa
    assert r.status_code == 422
    assert any("falta casa" in e for e in r.json()["detalle"])
