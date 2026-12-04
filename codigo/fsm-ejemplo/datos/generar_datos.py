"""Genera los datos de ejemplo: dos meses de Fibra Ejemplo en Las Acacias (octubre y noviembre de 2026).

Uso (desde la carpeta fsm-ejemplo):  python datos/generar_datos.py

La semilla es fija: cada vez que lo corres salen exactamente los mismos archivos. Octubre es la
historia (sirve de base para las reincidencias a 30 días) y noviembre es «el mes» de los indicadores.

Lo que está sembrado a propósito, para que las prácticas tengan algo que encontrar:
  - Martes 10 de noviembre: el día típico del capítulo 01 (20 instalaciones, 8 reparaciones y 2 retiros),
    con la asignación manual del despachador.
  - Domingo 1 de noviembre, de 3:12 a 8:52: cae la tarjeta 5 de OLT-NORTE-1 (problema PS-3108) y llegan
    30 reparaciones; muchas caen en casas que Raúl reparó en octubre.
  - Hugo deja conectores sucios: sus clientes vuelven en 1 a 6 días.
  - Lorena configura mal el Wi-Fi: sus instalaciones vuelven a los 9 a 27 días.
  - La caja NAP-ACA-22 tiene humedad hasta que Ernesto la cambia el 24 de noviembre.
  - El modelo de ONT C-120 falla más que los otros, y Ernesto suele reiniciarla en vez de cambiarla.
  - Tres seriales mal tecleados por Hugo, una ONT retirada sin registrar por Jorge.
"""
import csv
import random
import sys
from datetime import date, datetime, time, timedelta
from pathlib import Path

DATOS = Path(__file__).resolve().parent
sys.path.insert(0, str(DATOS.parent))

from api.maquina import verificar_historia  # noqa: E402
from comun import (CENTRAL_NORTE_XY, VELOCIDAD_M_POR_MIN, MINUTOS_ESTACIONAR, a_latlon, calle_de,  # noqa: E402
                   leer_turno, manzana_de, nap_de, trabaja, xy_casa, xy_nap, zona_de)
from modelo.tipos import TIPOS  # noqa: E402
from modelo.validador import validar_fila  # noqa: E402

SEMILLA = 2026
rng = random.Random(SEMILLA)

INICIO, FIN = date(2026, 10, 1), date(2026, 11, 30)
MASIVA_INICIO, MASIVA_FIN = datetime(2026, 11, 1, 3, 12), datetime(2026, 11, 1, 8, 52)
DIA_TIPICO = date(2026, 11, 10)
CAMBIO_NAP_22 = date(2026, 11, 24)
NAP_HUMEDA = "NAP-ACA-22"
FRANJAS = [(8, 11), (11, 14), (14, 17)]          # ventanas de cita de tres horas
CAP_FRANJA, CAP_DIA = 210, 480                    # minutos (duración + 15 de traslado) por franja y por día

TECNICOS = [
    dict(id="T01", nombre="Jorge", empresa="Fibra Ejemplo", habilidades="instalacion;reparacion;factibilidad", zona="ACA-1", turno="lun-vie 08:00-17:00"),
    dict(id="T02", nombre="Marta", empresa="Fibra Ejemplo", habilidades="instalacion;reparacion", zona="ACA-2", turno="lun-vie 08:00-17:00"),
    dict(id="T03", nombre="Raúl", empresa="Fibra Ejemplo", habilidades="reparacion;retiro", zona="ACA-1;ACA-2", turno="lun-vie 08:00-17:00"),
    dict(id="T04", nombre="Camila", empresa="Fibra Ejemplo", habilidades="instalacion;reparacion;retiro", zona="ACA-1", turno="mar-sab 08:00-17:00"),
    dict(id="T05", nombre="Ernesto", empresa="Fibra Ejemplo", habilidades="reparacion;planta_externa", zona="ACA-1;ACA-2", turno="lun-vie 08:00-17:00"),
    dict(id="T06", nombre="Lorena", empresa="Fibra Ejemplo", habilidades="instalacion;factibilidad", zona="ACA-2", turno="mar-sab 08:00-17:00"),
    dict(id="T07", nombre="Hugo", empresa="Cuadrillas del Valle", habilidades="instalacion;reparacion;retiro", zona="ACA-2", turno="lun-sab 07:00-16:00"),
    dict(id="T08", nombre="Ramón", empresa="Cuadrillas del Valle", habilidades="instalacion;planta_externa", zona="ACA-1;ACA-2", turno="lun-sab 07:00-16:00"),
]
TEC = {t["id"]: t for t in TECNICOS}
INSTALADORES = [t["id"] for t in TECNICOS if "instalacion" in t["habilidades"]]

# Casas que ya usan otros cursos (ver la ficha de ejemplos): no reciben órdenes, salvo la luz roja de Carmen.
CASAS_FICHA = {12, 13, 14, 37, 40, 52, 61, 72, 88, 118, 143, 167, 170, 172, 196, 203, 214, 215, 219, 221,
               225, 226, 227, 231, 233, 238, 240, 250, 280, 282, 305, 310, 395, 409}
NO_CLIENTES_FICHA = {170, 172, 238, 240}
SERIALES_FICHA = {14: "EJMP0001A2B3", 214: "EJMP0002D214", 231: "EJMP0002E531", 221: "EJMP0002D221",
                  52: "EJMP0001A052", 37: "EJMP0001C37A", 143: "EJMP0001B143", 282: "EJMP0001D282",
                  250: "EJMP0001147A", 409: "EJMP0001F29E", 196: "EJMP0003A0C9"}
MODELO = {"A": "A-210", "B": "B-310", "C": "C-120"}
PREFIJO = {"A": "EJMP0004", "B": "EJMP0005", "C": "EJMP0006"}   # series nuevas de este curso

CAUSAS = {  # código de causa: peso base en una reparación cualquiera
    "EQUIPO-ONT-FALLA": 10, "EQUIPO-ONT-ALIMENTACION": 6, "INST-CONECTOR-SUCIO": 8,
    "INST-ACOMETIDA-MAL-FIJADA": 7, "INST-WIFI-CONFIG": 12, "CASA-LATIGUILLO-DANADO": 9,
    "CASA-SIN-ENERGIA": 5, "RED-CORTE-ACOMETIDA": 6, "SIN-FALLA": 13,
}

seriales_usados = set(SERIALES_FICHA.values())


def serial_nuevo(marca: str) -> str:
    while True:
        s = PREFIJO[marca] + "".join(rng.choice("0123456789ABCDEF") for _ in range(4))
        if s not in seriales_usados:
            seriales_usados.add(s)
            return s


def marca_al_azar() -> str:
    return rng.choices("ABC", weights=[55, 25, 20])[0]


def plan_al_azar() -> int:
    return rng.choices([200, 500, 1000], weights=[55, 38, 7])[0]


def a_texto(m) -> str:
    return m.strftime("%Y-%m-%d %H:%M") if m else ""


def minutos(a, b) -> float:
    m = abs(a[0] - b[0]) + abs(a[1] - b[1])
    return 0.0 if m < 1 else m / VELOCIDAD_M_POR_MIN + MINUTOS_ESTACIONAR


# ---------------------------------------------------------------------------------------------
# 1. Las casas y los clientes al 1 de octubre
# ---------------------------------------------------------------------------------------------
clientes = {}   # casa -> dict(serial, modelo, plan, instalada, instalo)
candidatas = [c for c in range(1, 513) if c not in CASAS_FICHA and manzana_de(c) != 22]
manzana_22 = [c for c in range(1, 513) if manzana_de(c) == 22]       # la manzana de la caja con humedad
iniciales = rng.sample(candidatas, 140) + rng.sample(manzana_22, 13)
for casa in sorted(iniciales) + sorted(CASAS_FICHA - NO_CLIENTES_FICHA):
    if casa in SERIALES_FICHA:
        serial, marca = SERIALES_FICHA[casa], "A"
    else:
        marca = marca_al_azar()
        serial = serial_nuevo(marca)
    instalada = date(2025, 11, 20) + timedelta(days=rng.randint(10, 300))
    clientes[casa] = dict(serial=serial, modelo=MODELO[marca], plan=plan_al_azar(),
                          instalada=instalada, instalo=rng.choice(INSTALADORES))
clientes[14].update(plan=200, instalada=date(2025, 11, 20), instalo="T01")      # Elena, la primera clienta
clientes[214].update(plan=500, instalada=date(2025, 12, 5), instalo="T01")       # Carmen
casas_inicio = {c: dict(v) for c, v in clientes.items()}

# ---------------------------------------------------------------------------------------------
# 2. Agenda: capacidad de cada técnico por día y por franja
# ---------------------------------------------------------------------------------------------
carga_franja, carga_dia = {}, {}


def lugar(o):
    return xy_nap(o["nap"]) if o["casa"] is None else xy_casa(o["casa"])


def zona_orden(o):
    return zona_de(int(o["nap"][-2:]) if o["casa"] is None else manzana_de(o["casa"]))


def candidatos(habilidad, zona, dia):
    return [t["id"] for t in TECNICOS if habilidad in t["habilidades"].split(";")
            and zona in t["zona"].split(";") and trabaja(t["turno"], dia)]


def reservar(tec, dia, franja, minutos_):
    carga_franja[(tec, dia, franja)] = carga_franja.get((tec, dia, franja), 0) + minutos_
    carga_dia[(tec, dia)] = carga_dia.get((tec, dia), 0) + minutos_


def agendar(o, desde: date, franja_minima=0, excluir=None):
    """Busca el primer día y franja con un técnico que pueda (habilidad y zona) y tenga cupo."""
    tipo = TIPOS[o["tipo"]]
    necesita = tipo.duracion_min + 15
    for k in range(20):
        dia = desde + timedelta(days=k)
        if dia.weekday() == 6 or dia == DIA_TIPICO:      # domingo no se trabaja; el día típico está sembrado
            continue
        franjas = [0, 1, 2]
        rng.shuffle(franjas)
        for f in franjas:
            if k == 0 and f < franja_minima:
                continue
            libres = [t for t in candidatos(tipo.habilidad, zona_orden(o), dia) if t != excluir
                      and carga_franja.get((t, dia, f), 0) + necesita <= CAP_FRANJA
                      and carga_dia.get((t, dia), 0) + necesita <= CAP_DIA]
            if libres:
                tec = min(libres, key=lambda t: carga_dia.get((t, dia), 0) + rng.random() * 60)
                reservar(tec, dia, f, necesita)
                return dia, f, tec
    raise RuntimeError(f"no hay cupo para {o['tipo']} desde {desde}")


# ---------------------------------------------------------------------------------------------
# 3. Las órdenes, día por día
# ---------------------------------------------------------------------------------------------
ordenes = []
efectos = {}            # día -> funciones que cambian el registro de clientes ese día
futuros = {}            # día -> reparaciones que van a volver (reincidencias)
abierta_hasta = {}      # casa -> último día con una orden abierta
completadas = []        # (tecnico, casa, dia, tipo) para elegir las casas de la avería masiva
ultima_visita = {}      # casa -> último día en que se completó una orden allí


def efecto(dia, funcion):
    efectos.setdefault(dia, []).append(funcion)


def nueva(tipo, casa, creada, prioridad, nap=None, **extra):
    o = dict(tipo=tipo, casa=casa, nap=nap or (nap_de(manzana_de(casa)) if casa else None),
             creada=creada, prioridad=prioridad, visitas=[], previos=[], cancelada=None,
             codigo_causa=None, serial_instalado=None, serial_retirado=None, modelo_ont=None,
             plan=None, cadena=0, masiva=False, reasignar=False, serial_real=None)
    o.update(extra)
    if casa in clientes and o["modelo_ont"] is None and tipo not in ("instalacion", "traslado", "visita_comercial"):
        o["modelo_ont"] = clientes[casa]["modelo"]
    ordenes.append(o)
    return o


def hora_al_azar(dia, pesos=None):
    pesos = pesos or [1] * 24
    h = rng.choices(range(24), weights=pesos)[0]
    return datetime.combine(dia, time(h, rng.randint(0, 59)))


PESOS_RECLAMO = [1, 1, 1, 1, 1, 1, 2, 4, 6, 6, 5, 5, 4, 4, 4, 4, 5, 6, 8, 9, 9, 8, 5, 2]
PESOS_VENTA = [0] * 9 + [5, 6, 6, 5, 5, 6, 6, 6, 6, 5, 4, 2, 0, 0, 0]
PROB = {  # resultado de una visita: completada, cliente ausente, sin acceso, falta material, cancela antes
    "instalacion": (0.87, 0.07, 0.00, 0.03, 0.03),
    "traslado": (0.88, 0.06, 0.00, 0.03, 0.03),
    "reparacion": (0.89, 0.06, 0.02, 0.02, 0.01),
    "garantia": (0.89, 0.06, 0.02, 0.02, 0.01),
    "retiro": (0.66, 0.27, 0.05, 0.00, 0.02),
    "cambio_equipo": (0.91, 0.06, 0.00, 0.00, 0.03),
    "cambio_plan": (0.91, 0.06, 0.00, 0.00, 0.03),
    "visita_comercial": (0.92, 0.06, 0.00, 0.00, 0.02),
    "preventivo": (0.96, 0.00, 0.04, 0.00, 0.00),
}


def visita(o, dia, franja, tec, resultado, motivo=None):
    o["visitas"].append(dict(dia=dia, franja=franja, tec=tec, resultado=resultado, motivo=motivo,
                             orden=o, azar=rng.random()))


def programar(o, desde, franja_minima=0, forzado=None, resultado=None):
    """Decide las visitas de la orden: cuándo, quién y cómo termina cada una."""
    p = PROB[o["tipo"]]
    dia, franja, tec = forzado or agendar(o, desde, franja_minima)
    sorteo = rng.random()
    if resultado is None and sorteo > 1 - p[4] and dia <= FIN:          # el cliente cancela antes de la visita
        o["cancelada"] = ("CANCELADA_CLIENTE", dia, franja, tec)
        abierta_hasta[o["casa"]] = dia
        return
    for intento in range(2):
        if dia > FIN:                                                    # queda en el backlog
            visita(o, dia, franja, tec, "pendiente")
            abierta_hasta[o["casa"]] = FIN + timedelta(days=30)
            return
        r = resultado or rng.choices(["completada", "CLIENTE_AUSENTE", "SIN_ACCESO", "FALTA_MATERIAL"],
                                     weights=p[:4])[0]
        if intento == 1 and r != "completada" and rng.random() < 0.55:
            r = "completada"
        if r == "completada":
            visita(o, dia, franja, tec, "completada")
            abierta_hasta[o["casa"]] = dia
            al_completar(o, dia, tec)
            return
        if r == "FALTA_MATERIAL":
            visita(o, dia, franja, tec, "suspendida", "FALTA_MATERIAL")
        else:
            visita(o, dia, franja, tec, "fallida", r)
            if intento == 1:                                             # dos visitas fallidas: se cancela
                o["cancelada"] = ("EQUIPO_NO_RECUPERADO" if o["tipo"] == "retiro" else "CANCELADA_DOS_AUSENCIAS",
                                  dia, None, tec)
                abierta_hasta[o["casa"]] = dia
                return
        dia, franja, tec = agendar(o, dia + timedelta(days=rng.randint(1, 3)))
        resultado = None


def causa_al_azar(casa, dia, excluir_red=False):
    pesos = dict(CAUSAS)
    c = clientes.get(casa)
    if c and c["modelo"] == "C-120":
        pesos["EQUIPO-ONT-FALLA"] *= 4
    if c and c["instalo"] == "T07":
        pesos["INST-CONECTOR-SUCIO"] *= 3
    if nap_de(manzana_de(casa)) == NAP_HUMEDA and dia < CAMBIO_NAP_22 and not excluir_red:
        pesos["RED-NAP-HUMEDAD"] = 40
    return rng.choices(list(pesos), weights=list(pesos.values()))[0]


def al_completar(o, dia, tec):
    """Lo que cambia en el registro de clientes cuando la visita se completa, y si la falla va a volver."""
    casa, tipo = o["casa"], o["tipo"]
    completadas.append((tec, casa, dia, tipo))
    ultima_visita[casa] = max(dia, ultima_visita.get(casa, dia))
    if tipo == "instalacion":
        marca = marca_al_azar()
        o["serial_instalado"] = serial_nuevo(marca)
        o["modelo_ont"] = MODELO[marca]
        efecto(dia, lambda: clientes.__setitem__(casa, dict(serial=o["serial_instalado"], modelo=o["modelo_ont"],
                                                            plan=o["plan"], instalada=dia, instalo=tec)))
    elif tipo == "traslado":
        origen = o["origen"]
        efecto(dia, lambda: clientes.__setitem__(casa, dict(clientes.pop(origen), instalada=dia, instalo=tec)))
    elif tipo in ("reparacion", "garantia") and o["codigo_causa"] == "EQUIPO-ONT-FALLA":
        cambia = rng.random() < {"T05": 0.15, "T03": 0.85}.get(tec, 0.5)   # Ernesto reinicia; Raúl cambia
        if cambia:
            marca = rng.choice("AB")                                   # la de repuesto nunca es otra C-120
            o["serial_instalado"], o["serial_retirado"] = serial_nuevo(marca), clientes[casa]["serial"]
            nuevo = dict(serial=o["serial_instalado"], modelo=MODELO[marca])
            efecto(dia, lambda: clientes[casa].update(nuevo))
    elif tipo == "cambio_equipo":
        marca = rng.choice("AB")
        o["serial_instalado"], o["serial_retirado"] = serial_nuevo(marca), clientes[casa]["serial"]
        nuevo = dict(serial=o["serial_instalado"], modelo=MODELO[marca])
        efecto(dia, lambda: clientes[casa].update(nuevo))
    elif tipo == "retiro":
        o["serial_retirado"] = o["serial_baja"]
    seguimiento(o, dia, tec)


def seguimiento(o, dia, tec):
    """¿Esta casa va a volver a pedir una reparación? Aquí se siembran las reincidencias."""
    tipo = o["tipo"]
    if o["masiva"] or o["cadena"] >= 2 or tipo not in ("instalacion", "traslado", "reparacion", "garantia", "cambio_equipo"):
        return
    repara = tipo in ("reparacion", "garantia")
    if o["nap"] == NAP_HUMEDA and dia < CAMBIO_NAP_22:
        p, causa, rango = 0.55, "RED-NAP-HUMEDAD", (5, 20)
    elif tec == "T07":
        p, causa, rango = 0.20, "INST-CONECTOR-SUCIO", (1, 6)
    elif tec == "T06" and tipo in ("instalacion", "traslado"):
        p, causa, rango = 0.34, "INST-WIFI-CONFIG", (9, 27)
    elif repara and o["codigo_causa"] == "EQUIPO-ONT-FALLA" and not o["serial_instalado"]:
        p, causa, rango = (0.65 if o["modelo_ont"] == "C-120" else 0.15), "EQUIPO-ONT-FALLA", (4, 20)
    elif tec == "T05" and repara:
        p, causa, rango = 0.15, None, (8, 22)
    elif o["modelo_ont"] == "C-120":
        p, causa, rango = 0.25, "EQUIPO-ONT-FALLA", (3, 25)
    else:
        p, causa, rango = 0.04, None, (1, 30)
    if rng.random() < p:
        cuando = dia + timedelta(days=rng.randint(*rango))
        futuros.setdefault(cuando, []).append((o["casa"], causa, o["cadena"] + 1))


def crear_reparacion(casa, creada, causa=None, cadena=0, forzado=None, prioridad="alta", resultado=None, **extra):
    c = clientes[casa]
    dias = (creada.date() - c["instalada"]).days
    tipo = "garantia" if dias <= 30 else "reparacion"
    o = nueva(tipo, casa, creada, prioridad, cadena=cadena, **extra)
    o["codigo_causa"] = causa or causa_al_azar(casa, creada.date())
    franja_min = next((i for i, (h, _) in enumerate(FRANJAS) if h >= creada.hour + 2), 3)
    desde = creada.date() if franja_min < 3 else creada.date() + timedelta(days=1)
    programar(o, desde, franja_min if desde == creada.date() else 0, forzado=forzado, resultado=resultado)
    return o


def libre(casa, dia):
    return casa in clientes and casa not in CASAS_FICHA and abierta_hasta.get(casa, date(2000, 1, 1)) < dia


def no_clientes(dia):
    return [c for c in range(1, 513) if c not in clientes and c not in CASAS_FICHA
            and abierta_hasta.get(c, date(2000, 1, 1)) < dia]


def primera_falla(casa, dia):
    """Las fallas «de fondo» caen en casas sin visitas en los últimos 30 días: así toda reincidencia
    de los datos es una de las sembradas en seguimiento() y se puede explicar."""
    sin_visitas = (dia - ultima_visita.get(casa, date(2000, 1, 1))).days > 30
    return libre(casa, dia) and sin_visitas and (dia - clientes[casa]["instalada"]).days > 30


def peso_reparacion(casa, dia):
    c = clientes[casa]
    w = 1.0
    if c["modelo"] == "C-120":
        w *= 2.5
    if nap_de(manzana_de(casa)) == NAP_HUMEDA and dia < CAMBIO_NAP_22:
        w *= 5
    if c["instalo"] == "T07":
        w *= 1.5
    return w


def crear_instalacion(casa, creada, forzado=None, resultado=None):
    o = nueva("instalacion", casa, creada, "normal", plan=plan_al_azar())
    programar(o, creada.date() + timedelta(days=rng.randint(2, 5)), forzado=forzado, resultado=resultado)
    return o


def sembrar_dia_tipico():
    """El martes 10 de noviembre, con la asignación manual que hizo el despachador."""
    plan = ([("instalacion", "ACA-2", 0, t) for t in ["T02", "T02", "T06", "T06", "T07", "T07", "T08", "T08", "T06"]]
            + [("instalacion", "ACA-2", 1, t) for t in ["T02", "T07", "T08"]]
            + [("instalacion", "ACA-2", 2, "T06"), ("instalacion", "ACA-2", 2, "T04")]
            + [("instalacion", "ACA-1", f, t) for f, t in [(0, "T01"), (0, "T04"), (1, "T01"), (1, "T04"), (2, "T01"), (2, "T08")]]
            + [("reparacion", z, f, t) for z, f, t in [("ACA-1", 0, "T03"), ("ACA-2", 0, "T05"), ("ACA-1", 1, "T03"),
                                                       ("ACA-2", 1, "T05"), ("ACA-2", 1, "T03"), ("ACA-1", 2, "T05"),
                                                       ("ACA-2", 2, "T02"), ("ACA-1", 2, "T03")]]
            + [("retiro", "ACA-2", 1, "T07"), ("retiro", "ACA-1", 2, "T03")])
    hoy, ahora = DIA_TIPICO, date(2026, 11, 3)
    usadas = set()
    for tipo, zona, f, tec in plan:
        reservar(tec, hoy, f, TIPOS[tipo].duracion_min + 15)
        if tipo == "instalacion":
            casa = rng.choice([c for c in no_clientes(ahora) if zona_de(manzana_de(c)) == zona and c not in usadas])
            usadas.add(casa)
            crear_instalacion(casa, hora_al_azar(hoy - timedelta(days=rng.randint(3, 7)), PESOS_VENTA),
                              forzado=(hoy, f, tec), resultado="completada")
        else:
            casa = rng.choice([c for c in clientes if primera_falla(c, ahora) and zona_de(manzana_de(c)) == zona
                               and c not in usadas])
            usadas.add(casa)
            if tipo == "reparacion":
                creada = datetime.combine(hoy - timedelta(days=1), time(17)) + timedelta(minutes=rng.randint(0, 600))
                crear_reparacion(casa, creada, forzado=(hoy, f, tec), resultado="completada")
            else:
                c = clientes.pop(casa)
                o = nueva("retiro", casa, hora_al_azar(hoy - timedelta(days=6), PESOS_VENTA), "baja",
                          serial_baja=c["serial"], modelo_ont=c["modelo"])
                programar(o, hoy, forzado=(hoy, f, tec), resultado="completada")


def sembrar_masiva():
    """Domingo 1 de noviembre: cae la tarjeta 5 de OLT-NORTE-1 (PS-3108) y entran 30 reclamos."""
    de_raul = []
    for tec, casa, dia, tipo in completadas:
        en_octubre = date(2026, 10, 2) <= dia <= date(2026, 10, 31)
        if tec == "T03" and tipo in ("reparacion", "garantia") and en_octubre and casa not in de_raul:
            de_raul.append(casa)
    tardias = [c for c in de_raul if any(t == "T03" and k == c and d >= date(2026, 10, 25) for t, k, d, _ in completadas)]
    elegidas = tardias[:4] + [c for c in de_raul if c not in tardias][:12]
    elegidas = [c for c in elegidas if libre(c, MASIVA_INICIO.date())]
    resto = [c for c in clientes if libre(c, MASIVA_INICIO.date()) and c not in elegidas]
    elegidas += rng.sample(resto, 30 - len(elegidas))
    for i, casa in enumerate(elegidas):
        creada = MASIVA_INICIO + timedelta(minutes=13 + i * 11 + rng.randint(0, 8))
        o = nueva("reparacion", casa, creada, "alta", masiva=True, codigo_causa="RED-AVERIA-MASIVA")
        o["previos"].append((creada, "creada", None, "AGRUPADA_PS-3108"))
        if i % 4 == 1:                     # se recuperaron solas cuando volvió la tarjeta
            dia, f, tec = agendar(o, date(2026, 11, 2))
            o["cancelada"] = ("CANCELADA_AVERIA_MASIVA", dia, f, None)
            o["hora_cancelacion"] = datetime(2026, 11, 1, 9, 20) + timedelta(minutes=rng.randint(0, 70))
        else:                              # la ONT quedó colgada: hay que ir
            programar(o, date(2026, 11, 2), resultado="completada")


def sembrar_carmen():
    """La luz roja de Carmen (casa 214), a los diez meses de la instalación: un latiguillo pisado."""
    creada = datetime(2026, 10, 21, 7, 50)
    reservar("T03", creada.date(), 1, 60)
    return crear_reparacion(214, creada, causa="CASA-LATIGUILLO-DANADO", forzado=(creada.date(), 1, "T03"),
                            resultado="completada")


dia = INICIO
carmen = None
while dia <= FIN:
    for f in efectos.pop(dia - timedelta(days=1), []):  # lo que se completó ayer ya está en el registro
        f()
    for casa, causa, cadena in futuros.pop(dia, []):    # las reincidencias que vuelven hoy
        if libre(casa, dia):
            crear_reparacion(casa, hora_al_azar(dia, PESOS_RECLAMO), causa=causa, cadena=cadena)
    if dia == date(2026, 10, 21):
        carmen = sembrar_carmen()
    if dia == date(2026, 11, 1):
        sembrar_masiva()
    if dia == date(2026, 11, 3):
        sembrar_dia_tipico()
    domingo = dia.weekday() == 6
    # instalaciones vendidas hoy
    for _ in range(rng.choice([1, 2] if domingo else [2, 3, 3, 4])):
        casa = rng.choice(no_clientes(dia))
        crear_instalacion(casa, hora_al_azar(dia, PESOS_VENTA))
    # reclamos de hoy
    for _ in range(rng.choice([2, 3, 3, 4, 4, 5])):
        libres = [c for c in clientes if primera_falla(c, dia)]
        casa = rng.choices(libres, weights=[peso_reparacion(c, dia) for c in libres])[0]
        crear_reparacion(casa, hora_al_azar(dia, PESOS_RECLAMO))
    if not domingo:
        if rng.random() < 0.5:           # una baja: hay que retirar la ONT
            casa = rng.choice([c for c in clientes if libre(c, dia)])
            c = clientes.pop(casa)
            o = nueva("retiro", casa, hora_al_azar(dia, PESOS_VENTA), "baja", serial_baja=c["serial"], modelo_ont=c["modelo"])
            programar(o, dia + timedelta(days=rng.randint(3, 8)))
        if rng.random() < 0.3:
            casa = rng.choice([c for c in clientes if libre(c, dia)])
            programar(nueva("cambio_equipo", casa, hora_al_azar(dia, PESOS_VENTA), "normal"), dia + timedelta(days=rng.randint(1, 4)))
        if rng.random() < 0.3:
            casa = rng.choice([c for c in clientes if libre(c, dia)])
            programar(nueva("cambio_plan", casa, hora_al_azar(dia, PESOS_VENTA), "normal"), dia + timedelta(days=rng.randint(1, 4)))
        if rng.random() < 0.25:
            casa = rng.choice(no_clientes(dia))
            programar(nueva("visita_comercial", casa, hora_al_azar(dia, PESOS_VENTA), "normal"), dia + timedelta(days=rng.randint(1, 3)))
        if rng.random() < 0.12:
            origen = rng.choice([c for c in clientes if libre(c, dia)])
            destino = rng.choice(no_clientes(dia))
            o = nueva("traslado", destino, hora_al_azar(dia, PESOS_VENTA), "normal", origen=origen,
                      serial_instalado=clientes[origen]["serial"], modelo_ont=clientes[origen]["modelo"])
            abierta_hasta[origen] = FIN + timedelta(days=30)
            programar(o, dia + timedelta(days=rng.randint(3, 6)))
    if dia.weekday() == 4:               # los viernes se planifica el preventivo del miércoles siguiente
        for _ in range(2):
            nap = nap_de(rng.choice([m for m in range(1, 33) if m != 22]))
            o = nueva("preventivo", None, hora_al_azar(dia, PESOS_VENTA), "baja", nap=nap)
            programar(o, dia + timedelta(days=5), resultado="completada")
    if dia == date(2026, 11, 20):        # Leonor pide revisar la caja con humedad
        o = nueva("preventivo", None, datetime(2026, 11, 20, 16, 5), "alta", nap=NAP_HUMEDA,
                  codigo_causa="RED-NAP-HUMEDAD")
        reservar("T05", CAMBIO_NAP_22, 0, 75)
        programar(o, CAMBIO_NAP_22, forzado=(CAMBIO_NAP_22, 0, "T05"), resultado="completada")
    dia += timedelta(days=1)

# ---------------------------------------------------------------------------------------------
# 4. Las horas de cada visita: se ordena el día de cada técnico
# ---------------------------------------------------------------------------------------------
por_dia = {}
for o in ordenes:
    for v in o["visitas"]:
        if v["resultado"] != "pendiente":
            por_dia.setdefault((v["tec"], v["dia"]), []).append(v)

for (tec, dia), visitas in por_dia.items():
    _, entrada, _ = leer_turno(TEC[tec]["turno"])
    t = datetime.combine(dia, entrada)
    pos, almorzo = CENTRAL_NORTE_XY, False
    for v in sorted(visitas, key=lambda v: (v["franja"], v["azar"])):
        o = v["orden"]
        destino = lugar(o)
        viaje = minutos(pos, destino)
        if not almorzo and t >= datetime.combine(dia, time(12, 30)):
            t += timedelta(minutes=45)
            almorzo = True
        inicio = datetime.combine(dia, time(FRANJAS[v["franja"]][0]))
        salida = max(t, inicio - timedelta(minutes=viaje - rng.uniform(0, 15)))   # llega al abrir la ventana
        if rng.random() < 0.10:                       # tráfico, un trabajo anterior que se alargó...
            salida += timedelta(minutes=rng.uniform(40, 200))
        llegada = salida + timedelta(minutes=viaje)
        if v["resultado"] == "completada":
            trabajo = TIPOS[o["tipo"]].duracion_min * rng.uniform(0.8, 1.3)
        elif v["resultado"] == "fallida":
            trabajo = rng.uniform(10, 20)
        else:
            trabajo = rng.uniform(15, 30)
        fin = llegada + timedelta(minutes=trabajo)
        v["en_camino"], v["en_sitio"], v["fin"] = salida, llegada, fin
        t, pos = fin + timedelta(minutes=rng.uniform(2, 8)), destino

# ---------------------------------------------------------------------------------------------
# 5. La historia de estados de cada orden
# ---------------------------------------------------------------------------------------------
def ventana(dia, franja):
    a, b = FRANJAS[franja]
    return datetime.combine(dia, time(a)), datetime.combine(dia, time(b))


ordenes.sort(key=lambda o: o["creada"])
for n, o in enumerate(ordenes, start=30001):
    o["orden"] = f"OT-{n}"
carmen_id = carmen["orden"]

eventos = []
limite = datetime.combine(FIN, time(23, 59))
for o in ordenes:
    ev = []                                                  # (momento, estado, tecnico, motivo)

    def agregar(m, estado, tec=None, motivo=None):
        if ev and m <= ev[-1][0]:
            m = ev[-1][0] + timedelta(minutes=1)
        if m <= limite:
            ev.append((m.replace(second=0, microsecond=0), estado, tec, motivo))

    creada = o["creada"]
    agregar(creada, "creada", None, o["previos"][0][3] if o["previos"] else None)
    agenda = creada + timedelta(minutes=rng.randint(2, 40))
    visitas = o["visitas"]
    primera = visitas[0] if visitas else None
    if primera is None:                                       # cancelada antes de la primera visita
        motivo, dia_c, f_c, tec_c = o["cancelada"]
        o["ventana"] = ventana(dia_c, f_c)
        agregar(agenda, "agendada")
        cancela = o.get("hora_cancelacion") or max(agenda + timedelta(hours=2),
                                                   datetime.combine(dia_c - timedelta(days=1), time(rng.randint(9, 19))))
        agregar(cancela, "cancelada", None, motivo)
        o["tecnico"] = None
    else:
        # una de cada doce instalaciones se reprograma una vez antes de la primera visita
        dia1 = primera["dia"]
        if o["tipo"] == "instalacion" and rng.random() < 1 / 12 and (dia1 - creada.date()).days >= 3:
            antes = creada.date() + timedelta(days=1)
            if antes.weekday() == 6:
                antes += timedelta(days=1)
            if antes < dia1:
                agregar(agenda, "agendada")
                agregar(datetime.combine(antes - timedelta(days=1), time(19, 10)), "agendada", None, "REPROGRAMADA_CLIENTE")
            else:
                agregar(agenda, "agendada")
        else:
            agregar(agenda, "agendada")
        for i, v in enumerate(visitas):
            if i > 0:
                agregar(visitas[i - 1]["fin"] + timedelta(minutes=rng.randint(20, 180)), "agendada", None, "NUEVA_VISITA")
            noche = datetime.combine(v["dia"] - timedelta(days=1), time(18)) + timedelta(minutes=rng.randint(0, 90))
            asigna = noche if ev and noche > ev[-1][0] else ev[-1][0] + timedelta(minutes=rng.randint(5, 20))
            if v["resultado"] == "pendiente":
                if asigna <= limite:
                    agregar(asigna, "asignada", v["tec"])
                o["tecnico"] = v["tec"] if asigna <= limite else None
                break
            if asigna == noche and rng.random() < 0.06:        # el despacho la reasigna a primera hora
                otros = [t for t in candidatos(TIPOS[o["tipo"]].habilidad, zona_orden(o), v["dia"]) if t != v["tec"]]
                if otros:
                    agregar(noche, "asignada", rng.choice(otros))
                    asigna = datetime.combine(v["dia"], time(6, 50)) + timedelta(minutes=rng.randint(0, 15))
                    if asigna < v["en_camino"]:
                        agregar(asigna, "asignada", v["tec"], "REASIGNADA")
                    else:
                        agregar(noche + timedelta(minutes=30), "asignada", v["tec"], "REASIGNADA")
                else:
                    agregar(asigna, "asignada", v["tec"])
            else:
                agregar(asigna, "asignada", v["tec"])
            agregar(v["en_camino"], "en_camino", v["tec"])
            agregar(v["en_sitio"], "en_sitio", v["tec"])
            agregar(v["fin"], v["resultado"], v["tec"], v["motivo"])
            o["tecnico"] = v["tec"]
        if o["cancelada"]:
            agregar(visitas[-1]["fin"] + timedelta(minutes=rng.randint(30, 240)), "cancelada", None, o["cancelada"][0])
        ultima = visitas[-1]
        o["ventana"] = ventana(ultima["dia"], ultima["franja"])
    if o["tipo"] == "preventivo":
        o["ventana"] = (None, None)
    o["eventos"] = ev
    verificar_historia([e[1] for e in ev], [e[3] for e in ev])
    o["estado_final"] = ev[-1][1]
    for m, estado, tec, motivo in ev:
        eventos.append(dict(orden=o["orden"], momento=a_texto(m), estado=estado, tecnico=tec or "", motivo=motivo or ""))


def codigo_cierre(o):
    if o["estado_final"] == "completada":
        return "COMPLETADA_SIN_FALLA" if o["codigo_causa"] == "SIN-FALLA" else "COMPLETADA"
    if o["estado_final"] == "cancelada":
        return o["eventos"][-1][3]
    if o["estado_final"] in ("fallida", "suspendida"):
        return o["eventos"][-1][3]
    return ""


# Lo que no se llegó a hacer no tiene serial ni causa.
for o in ordenes:
    if o["estado_final"] != "completada":
        o["serial_instalado"] = o["serial_retirado"] = None
        if not o["masiva"]:
            o["codigo_causa"] = None

# ---------------------------------------------------------------------------------------------
# 6. Las tres camionetas del capítulo 09: Jorge, Marta y Hugo en noviembre
# ---------------------------------------------------------------------------------------------
CAMIONETAS = ["T01", "T02", "T07"]
nov = [o for o in ordenes if o["estado_final"] == "completada" and o["tecnico"] in CAMIONETAS
       and o["eventos"][-1][0].date() >= date(2026, 11, 1)]

# Hugo teclea mal tres seriales (dos caracteres cambiados de lugar, como en la casa 231).
def transponer(s):
    for i in range(len(s) - 2, 7, -1):
        if s[i] != s[i + 1]:
            t = s[:i] + s[i + 1] + s[i] + s[i + 2:]
            if t not in seriales_usados:
                return t
    return s[:-1] + ("0" if s[-1] != "0" else "1")


errores_hugo = [o for o in nov if o["tecnico"] == "T07" and o["tipo"] == "instalacion"][2::4][:3]
for o in errores_hugo:
    o["serial_real"] = o["serial_instalado"]
    o["serial_instalado"] = transponer(o["serial_real"])
# Jorge cambia una ONT y no registra la que retira.
olvido_jorge = [o for o in nov if o["tecnico"] == "T01" and o["tipo"] in ("reparacion", "garantia")
                and o["eventos"][-1][0].date() >= date(2026, 11, 16) and not o["serial_instalado"]][0]
olvido_jorge["codigo_causa"] = "EQUIPO-ONT-FALLA"
olvido_jorge["serial_instalado"] = serial_nuevo("A")
olvido_jorge["serial_retirado"] = None
olvido_jorge["serial_olvidado"] = clientes.get(olvido_jorge["casa"], {}).get("serial") or serial_nuevo("B")

cargas, consumos = [], []
GRANEL = {"conector_sc_apc": (40, 30), "cable_acometida_m": (600, 300), "roseta": (10, 6), "grapa": (300, 200)}
lunes = [date(2026, 11, 2) + timedelta(weeks=k) for k in range(5)]
for tec in CAMIONETAS:
    suyas = [o for o in nov if o["tecnico"] == tec]
    for k, l in enumerate(lunes):
        semana = [o for o in suyas if l <= o["eventos"][-1][0].date() < l + timedelta(days=7)]
        hora = a_texto(datetime.combine(l, time(7, 0)))
        for material, (inicial, recarga) in GRANEL.items():
            cargas.append(dict(fecha=hora, tecnico=tec, material=material, serial="", cantidad=inicial if k == 0 else recarga))
        nuevas = [o.get("serial_real") or o["serial_instalado"] for o in semana
                  if o["serial_instalado"] and o["tipo"] != "traslado"]
        repuesto = [serial_nuevo(rng.choice("AB")) for _ in range(2 if k in (0, 2) else 1)]
        for s in nuevas + repuesto:
            cargas.append(dict(fecha=hora, tecnico=tec, material="ont", serial=s, cantidad=1))
    for o in suyas:
        m = a_texto(o["eventos"][-1][0])
        def consumo(material, cantidad, serial="", movimiento="consumo"):
            consumos.append(dict(fecha=m, orden=o["orden"], tecnico=tec, material=material, serial=serial,
                                 cantidad=cantidad, movimiento=movimiento))
        if o["tipo"] in ("instalacion", "traslado"):
            if o["tipo"] == "instalacion":
                consumo("ont", 1, o["serial_instalado"])
            consumo("conector_sc_apc", 2)
            consumo("cable_acometida_m", rng.randint(30, 120))
            consumo("roseta", 1)
            consumo("grapa", rng.randint(10, 25))
        elif o["tipo"] in ("reparacion", "garantia", "cambio_equipo"):
            if o["serial_instalado"]:
                consumo("ont", 1, o["serial_instalado"])
            if o["serial_retirado"]:
                consumo("ont", 1, o["serial_retirado"], "retiro")
            if o["codigo_causa"] in ("INST-CONECTOR-SUCIO", "INST-ACOMETIDA-MAL-FIJADA", "RED-CORTE-ACOMETIDA", "CASA-LATIGUILLO-DANADO"):
                consumo("conector_sc_apc", rng.randint(1, 2))
            if o["codigo_causa"] in ("INST-ACOMETIDA-MAL-FIJADA", "RED-CORTE-ACOMETIDA"):
                consumo("cable_acometida_m", rng.randint(15, 60))
                consumo("grapa", rng.randint(5, 15))
        elif o["tipo"] == "retiro":
            consumo("ont", 1, o["serial_retirado"], "retiro")
        elif o["tipo"] == "cambio_plan":
            consumo("conector_sc_apc", 1)

# El conteo físico del 30 de noviembre: lo teórico menos lo que de verdad no está.
conteo = []
for tec in CAMIONETAS:
    seriales = {}
    granel = {}
    for c in cargas:
        if c["tecnico"] == tec:
            if c["serial"]:
                seriales[c["serial"]] = seriales.get(c["serial"], 0) + 1
            else:
                granel[c["material"]] = granel.get(c["material"], 0) + c["cantidad"]
    for c in consumos:
        if c["tecnico"] == tec:
            signo = 1 if c["movimiento"] == "retiro" else -1
            if c["serial"]:
                seriales[c["serial"]] = seriales.get(c["serial"], 0) + signo
            else:
                granel[c["material"]] = granel.get(c["material"], 0) + signo * c["cantidad"]
    # Lo físico: las ONT que Hugo instaló con el serial mal tecleado ya no están en la camioneta.
    for o in errores_hugo:
        if o["tecnico"] == tec:
            seriales[o["serial_real"]] = 0
            seriales[o["serial_instalado"]] = 0
    if tec == "T01":
        seriales[olvido_jorge["serial_olvidado"]] = 1          # la ONT retirada viaja en la camioneta
    ajustes = {"T01": {"cable_acometida_m": -18}, "T02": {"conector_sc_apc": -6, "roseta": -1, "cable_acometida_m": 6},
               "T07": {"cable_acometida_m": -25, "grapa": -40}}[tec]
    hora = "2026-11-30 18:30"
    for s, n in sorted(seriales.items()):
        if n > 0:
            conteo.append(dict(fecha=hora, tecnico=tec, material="ont", serial=s, cantidad=n))
    for material in GRANEL:
        conteo.append(dict(fecha=hora, tecnico=tec, material=material, serial="",
                           cantidad=granel.get(material, 0) + ajustes.get(material, 0)))

# ---------------------------------------------------------------------------------------------
# 7. Mediciones de cierre (capítulo 08) y auditoría de fotos (capítulo 11)
# ---------------------------------------------------------------------------------------------
reincide = {}
for o in ordenes:
    if o["tipo"] in ("reparacion", "garantia") and o["codigo_causa"] == "INST-CONECTOR-SUCIO":
        reincide.setdefault(o["casa"], []).append(o["creada"])

mediciones = []
for o in ordenes:
    if o["tipo"] not in ("instalacion", "traslado") or o["estado_final"] != "completada":
        continue
    tec, fin = o["tecnico"], o["eventos"][-1][0]
    plan = o.get("plan") or clientes.get(o["casa"], {}).get("plan") or 200
    potencia = rng.gauss(-21.4, 0.12)
    sucio = any(fin < m <= fin + timedelta(days=7) for m in reincide.get(o["casa"], []))
    if sucio and rng.random() < 0.8:
        potencia = rng.uniform(-25.6, -24.2)                       # conector sucio: no pasa
    elif tec == "T07" and rng.random() < 0.3:
        potencia = rng.uniform(-25.8, -24.1)                       # Hugo: otro conector sin limpiar
    elif tec == "T07":
        potencia -= rng.uniform(0, 1.5)
    if o["nap"] == NAP_HUMEDA and fin.date() < CAMBIO_NAP_22:
        potencia -= rng.uniform(1.0, 1.8)
    medio = "wifi" if rng.random() < {"T06": 0.75, "T07": 0.6}.get(tec, 0.12) else "cable"
    if medio == "cable":
        factor = rng.uniform(0.94, 1.12) if rng.random() > 0.03 else rng.uniform(0.70, 0.88)
    else:
        factor = {200: rng.uniform(0.62, 1.05), 500: rng.uniform(0.32, 0.80), 1000: rng.uniform(0.18, 0.45)}[plan]
    mediciones.append(dict(orden=o["orden"], potencia_dbm=round(potencia, 1), velocidad_mbps=round(plan * factor),
                           medio=medio, plan_mbps=plan))

TASA_RECHAZO = {"T01": 0.03, "T02": 0.05, "T03": 0.03, "T04": 0.04, "T05": 0.06, "T06": 0.10, "T07": 0.22, "T08": 0.07}
MOTIVOS = ["foto de la roseta borrosa", "acometida sin grapas", "sin foto de la medición", "caja NAP desordenada",
           "falta la etiqueta del cliente en la caja NAP", "cable sin curva de reserva"]
auditorias = []
for o in ordenes:
    if o["estado_final"] != "completada" or o["tipo"] == "preventivo":
        continue
    fin = o["eventos"][-1][0].date()
    p = TASA_RECHAZO[o["tecnico"]]
    rechazada = rng.random() < p
    auditorias.append(dict(orden=o["orden"], tecnico=o["tecnico"], empresa=TEC[o["tecnico"]]["empresa"],
                           semana=(fin - timedelta(days=fin.weekday())).isoformat(),
                           resultado="rechazada" if rechazada else "aprobada",
                           motivo=rng.choice(MOTIVOS) if rechazada else ""))

# ---------------------------------------------------------------------------------------------
# 8. Escribir los CSV
# ---------------------------------------------------------------------------------------------
def escribir(nombre, filas, columnas):
    with open(DATOS / nombre, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columnas, lineterminator="\n")
        w.writeheader()
        for fila in filas:
            w.writerow({c: fila.get(c, "") for c in columnas})
    print(f"  {nombre:<16} {len(filas):>5} filas")


casas = []
for casa in range(1, 513):
    m = manzana_de(casa)
    lat, lon = a_latlon(*xy_casa(casa))
    c = casas_inicio.get(casa)
    casas.append(dict(casa=casa, manzana=m, calle=calle_de(casa), lat=lat, lon=lon, nap=nap_de(m), zona=zona_de(m),
                      serial_ont=c["serial"] if c else "", modelo_ont=c["modelo"] if c else "",
                      plan_mbps=c["plan"] if c else "", instalada=c["instalada"].isoformat() if c else "",
                      instalo=c["instalo"] if c else ""))

filas_ordenes = []
for o in ordenes:
    vi, vf = o["ventana"]
    fila = dict(orden=o["orden"], tipo=o["tipo"], casa=o["casa"] or "", creada=a_texto(o["creada"]),
                ventana_inicio=a_texto(vi), ventana_fin=a_texto(vf), prioridad=o["prioridad"],
                habilidad=TIPOS[o["tipo"]].habilidad, tecnico=o["tecnico"] or "", estado_final=o["estado_final"],
                codigo_cierre=codigo_cierre(o), codigo_causa=o["codigo_causa"] or "",
                serial_instalado=o["serial_instalado"] or "", serial_retirado=o["serial_retirado"] or "",
                nap=o["nap"] or "", modelo_ont=o["modelo_ont"] or "")
    errores = validar_fila({k: str(v) for k, v in fila.items()})
    if errores:
        raise SystemExit(f"{o['orden']} no pasa el validador: {errores}")
    filas_ordenes.append(fila)

print("Datos de Fibra Ejemplo en Las Acacias (octubre y noviembre de 2026), semilla", SEMILLA)
escribir("casas.csv", casas, list(casas[0]))
escribir("tecnicos.csv", TECNICOS, list(TECNICOS[0]))
escribir("ordenes.csv", filas_ordenes, list(filas_ordenes[0]))
escribir("eventos.csv", eventos, ["orden", "momento", "estado", "tecnico", "motivo"])
escribir("mediciones.csv", mediciones, ["orden", "potencia_dbm", "velocidad_mbps", "medio", "plan_mbps"])
escribir("cargas.csv", cargas, ["fecha", "tecnico", "material", "serial", "cantidad"])
escribir("consumos.csv", consumos, ["fecha", "orden", "tecnico", "material", "serial", "cantidad", "movimiento"])
escribir("conteo.csv", conteo, ["fecha", "tecnico", "material", "serial", "cantidad"])
escribir("auditorias.csv", auditorias, ["orden", "tecnico", "empresa", "semana", "resultado", "motivo"])
print(f"La luz roja de Carmen (casa 214) es la orden {carmen_id}.")
print("Seriales mal tecleados por Hugo:", ", ".join(f"{o['orden']} ({o['serial_real']} -> {o['serial_instalado']})" for o in errores_hugo))
print(f"ONT retirada sin registrar por Jorge: {olvido_jorge['orden']} ({olvido_jorge['serial_olvidado']})")
