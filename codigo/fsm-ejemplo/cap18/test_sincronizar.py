"""Prueba del simulador de sincronización (capítulo 18). Corre con:  python -m pytest cap18 -q"""
import pytest
from fastapi.testclient import TestClient

from api.app import app
from cap18.sincronizar import simular


@pytest.mark.parametrize("regla", ["en-orden", "sin-orden"])
@pytest.mark.parametrize("semilla", [1, 2, 3])
def test_ninguna_orden_se_pierde_ni_se_duplica(tmp_path, monkeypatch, regla, semilla):
    monkeypatch.setenv("FSM_DB", str(tmp_path / "sim.db"))
    r = simular(TestClient(app), semilla=semilla, regla=regla, conflicto=semilla == 3, mostrar=lambda *a: None)
    assert r["ordenes"] == r["esperadas"]
    assert r["no_completadas"] == []
    assert r["ordenes_duplicadas"] == 0 and r["eventos_duplicados"] == 0
    if regla == "en-orden":
        assert r["fuera_de_orden"] == 0
