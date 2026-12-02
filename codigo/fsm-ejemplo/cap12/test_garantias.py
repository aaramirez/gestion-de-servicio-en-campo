"""Pruebas de las reglas de garantía (capítulo 12). Corre con:  python -m pytest cap12 -q"""
from datetime import date, timedelta

import pytest

from cap12.garantias import OPERADOR, PLAZO_EQUIPO, PLAZO_MANO_DE_OBRA, decidir

INSTALADA = date(2026, 10, 5)
CONTRATISTA = "Cuadrillas del Valle"


def dia(n):
    return INSTALADA + timedelta(days=n)


def test_el_dia_30_todavia_esta_en_garantia():
    d = decidir(INSTALADA, dia(PLAZO_MANO_DE_OBRA), "INST-CONECTOR-SUCIO", CONTRATISTA)
    assert d.garantia == "mano_de_obra"
    assert d.paga == CONTRATISTA


def test_el_dia_31_ya_no():
    d = decidir(INSTALADA, dia(PLAZO_MANO_DE_OBRA + 1), "INST-CONECTOR-SUCIO", CONTRATISTA)
    assert d.garantia is None
    assert d.paga == OPERADOR


def test_el_mismo_dia_de_la_instalacion_es_el_dia_0():
    assert decidir(INSTALADA, INSTALADA, "INST-WIFI-CONFIG", CONTRATISTA).garantia == "mano_de_obra"


def test_cuadrilla_propia_paga_el_operador():
    d = decidir(INSTALADA, dia(3), "INST-ACOMETIDA-MAL-FIJADA", OPERADOR)
    assert (d.garantia, d.paga) == ("mano_de_obra", OPERADOR)


@pytest.mark.parametrize("n, esperado", [(PLAZO_EQUIPO - 1, "equipo"), (PLAZO_EQUIPO, "equipo"), (PLAZO_EQUIPO + 1, None)])
def test_plazo_del_equipo(n, esperado):
    assert decidir(INSTALADA, dia(n), "EQUIPO-ONT-FALLA", CONTRATISTA).garantia == esperado


def test_ano_bisiesto_el_plazo_son_dias_no_fechas():
    # Instalada el 1 de marzo de 2027: el día 365 es el 29 de febrero de 2028, no el 1 de marzo.
    instalada = date(2027, 3, 1)
    assert decidir(instalada, date(2028, 2, 29), "EQUIPO-ONT-FALLA", None).garantia == "equipo"
    assert decidir(instalada, date(2028, 3, 1), "EQUIPO-ONT-FALLA", None).garantia is None


def test_el_equipo_lo_paga_el_fabricante_aunque_sea_dentro_de_los_30_dias():
    d = decidir(INSTALADA, dia(10), "EQUIPO-ONT-FALLA", CONTRATISTA)
    assert (d.garantia, d.paga) == ("equipo", "fabricante (RMA)")


def test_dano_del_cliente_no_tiene_garantia():
    d = decidir(INSTALADA, dia(5), "CASA-LATIGUILLO-DANADO", CONTRATISTA)
    assert (d.garantia, d.paga) == (None, "cliente")


def test_la_red_la_paga_el_operador():
    d = decidir(INSTALADA, dia(5), "RED-AVERIA-MASIVA", CONTRATISTA)
    assert (d.garantia, d.paga) == (None, OPERADOR)


def test_sin_fecha_de_instalacion_paga_el_operador():
    d = decidir(None, dia(5), "INST-CONECTOR-SUCIO", CONTRATISTA)
    assert (d.garantia, d.paga) == (None, OPERADOR)


def test_sin_codigo_de_causa_no_hay_garantia():
    assert decidir(INSTALADA, dia(2), None, CONTRATISTA).garantia is None


def test_una_falla_antes_de_la_instalacion_es_un_error_de_datos():
    with pytest.raises(ValueError):
        decidir(INSTALADA, dia(-1), "INST-CONECTOR-SUCIO", CONTRATISTA)
