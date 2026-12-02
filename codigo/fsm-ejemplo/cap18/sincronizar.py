"""Capítulo 18: tres teléfonos trabajan sin señal y sincronizan contra la API del capítulo 17.

Uso (desde la carpeta fsm-ejemplo). Con la API levantada en otra terminal:
    python -m uvicorn api.app:app --port 8000
    python -m cap18.sincronizar
O sin levantar nada (la API corre dentro del script, con una base temporal):
    python -m cap18.sincronizar --sin-servidor
Opciones:
    --regla en-orden | sin-orden    cómo vacía cada teléfono su cola de cambios (ver abajo)
    --cortes 0.3                    probabilidad de que un envío no salga del teléfono
    --perdidas 0.15                 probabilidad de que el servidor reciba el cambio pero la respuesta se pierda
    --conflicto                     el despacho reasigna una orden que el técnico ya empezó sin señal
    --semilla 18                    otra semilla, otra mañana

Cómo trabaja cada teléfono:
  - Guarda primero: cada paso (en camino, en sitio, completada) entra a una cola local con una clave única.
  - Sincroniza después, cuando hay señal. Si no recibe respuesta, reintenta con la MISMA clave: si el
    servidor ya lo había guardado, responde «repetida» y no se duplica nada (idempotencia).
  - Regla «en-orden»: manda la cola de a uno, del más viejo al más nuevo, y se detiene en el primer
    corte. Nada llega fuera de orden.
  - Regla «sin-orden»: manda todo lo pendiente a la vez, en cualquier orden (como varias subidas en
    paralelo). Lo que llega antes de tiempo, el servidor lo rechaza (409, transición prohibida) y queda
    en la cola para el próximo intento.
  - Conflicto: si el despacho reasignó la orden, el servidor rechaza los cambios del técnico anterior
    (409, orden reasignada). La regla de este FSM: gana el servidor; el teléfono descarta esos cambios
    y avisa al técnico.
Al final se verifica con la API que ninguna orden se perdió ni se duplicó.
"""
import argparse
import random
import tempfile
import uuid
from datetime import datetime, timedelta
from pathlib import Path

import comun  # noqa: F401  (acentos bien en cualquier terminal)

TELEFONOS = [("T01", "Jorge"), ("T02", "Marta"), ("T07", "Hugo")]
INICIO = datetime(2026, 11, 10, 8, 0)
PASOS = ["en_camino", "en_sitio", "completada"]


class SinSenal(Exception):
    pass


class Red:
    """Una red que falla: a veces el pedido no sale, a veces sale y la respuesta no vuelve."""

    def __init__(self, cliente, rng, cortes, perdidas, estadistica):
        self.cliente, self.rng, self.cortes, self.perdidas, self.e = cliente, rng, cortes, perdidas, estadistica

    def enviar(self, metodo, ruta, **kw):
        self.e["envios"] += 1
        if self.rng.random() < self.cortes:
            self.e["cortes"] += 1
            raise SinSenal("el pedido no salió del teléfono")
        r = self.cliente.request(metodo, ruta, **kw)
        if self.rng.random() < self.perdidas:
            self.e["respuestas_perdidas"] += 1
            raise SinSenal("el servidor lo recibió, pero la respuesta se perdió")
        return r


def insistir(red, metodo, ruta, **kw):
    """El despacho trabaja en la oficina: insiste con la misma clave hasta que le contesten."""
    for _ in range(50):
        try:
            return red.enviar(metodo, ruta, **kw)
        except SinSenal:
            continue
    raise RuntimeError("la red no respondió en 50 intentos")


class Telefono:
    def __init__(self, tecnico, nombre, corrida):
        self.tecnico, self.nombre, self.corrida = tecnico, nombre, corrida
        self.trabajo = []           # [orden, tipo, próximo paso]
        self.cola = []              # cambios guardados en el teléfono que el servidor todavía no confirmó
        self.n = 0
        self.avisos = []

    def bajar_ordenes(self, red):
        r = red.enviar("GET", "/ordenes", params={"tecnico": self.tecnico, "estado": "asignada"})
        conocidas = {t[0] for t in self.trabajo}
        for o in r.json():
            if o["orden"] not in conocidas:
                self.trabajo.append([o["orden"], o["tipo"], 0])

    def trabajar(self, reloj):
        """Avanza un paso de la primera orden que tenga pendiente. No necesita señal."""
        for t in self.trabajo:
            orden, tipo, paso = t
            if paso < len(PASOS):
                self.n += 1
                cambio = {"orden": orden, "estado": PASOS[paso], "tecnico": self.tecnico,
                          "momento_campo": reloj.isoformat(timespec="minutes"),
                          "clave": f"{self.corrida}-{self.tecnico}-{self.n:03d}"}
                if PASOS[paso] == "completada":
                    if tipo == "instalacion":
                        cambio["serial_instalado"] = f"EJMP0007{int(orden[3:]) % 65536:04X}"
                    else:
                        cambio["codigo_causa"] = "INST-CONECTOR-SUCIO"
                self.cola.append(cambio)
                t[2] += 1
                return True
        return False

    def sincronizar(self, red, regla, e):
        pendientes = list(self.cola) if regla == "sin-orden" else self.cola[:1]
        if regla == "sin-orden":
            random.Random(len(self.cola) + e["envios"]).shuffle(pendientes)
        while pendientes:
            c = pendientes.pop(0)
            if c not in self.cola:
                continue
            cuerpo = {k: v for k, v in c.items() if k not in ("orden", "clave")}
            try:
                r = red.enviar("POST", f"/ordenes/{c['orden']}/transiciones", json=cuerpo,
                               headers={"Idempotency-Key": c["clave"]})
            except SinSenal:
                if regla == "en-orden":
                    return          # se corta: el resto espera, en orden
                continue
            datos = r.json()
            if r.status_code == 200:
                self.cola.remove(c)
                e["confirmados"] += 1
                if datos.get("repetida"):
                    e["repetidas_reconocidas"] += 1
            elif r.status_code == 409 and datos.get("error") == "transicion_prohibida":
                e["fuera_de_orden"] += 1           # llegó antes que el paso anterior: queda en la cola
            elif r.status_code == 409 and datos.get("error") == "orden_reasignada":
                descartados = [x for x in self.cola if x["orden"] == c["orden"]]
                for x in descartados:
                    self.cola.remove(x)
                self.trabajo = [t for t in self.trabajo if t[0] != c["orden"]]
                e["conflictos"] += 1
                self.avisos.append(f"{self.nombre}: la orden {c['orden']} fue reasignada a "
                                   f"{datos['tecnico_actual']}; se descartan {len(descartados)} cambios hechos sin señal")
            else:
                raise RuntimeError(f"respuesta inesperada {r.status_code}: {datos}")
            if regla == "en-orden" and not pendientes and self.cola:
                pendientes = self.cola[:1]

    def ocupado(self):
        return bool(self.cola) or any(t[2] < len(PASOS) for t in self.trabajo)


def simular(cliente, semilla=18, cortes=0.3, perdidas=0.15, regla="en-orden", conflicto=False, por_telefono=5,
            mostrar=print):
    rng = random.Random(semilla)
    corrida = f"sim{semilla}-{uuid.uuid4().hex[:6]}"
    e = dict(envios=0, cortes=0, respuestas_perdidas=0, confirmados=0, repetidas_reconocidas=0,
             fuera_de_orden=0, conflictos=0)
    red = Red(cliente, rng, cortes, perdidas, e)
    manana = (datetime.now() + timedelta(days=1)).replace(hour=8, minute=0, second=0, microsecond=0)

    # 1. El despacho crea y asigna las órdenes (con la red que falla, pero insistiendo con la misma clave).
    creadas = []
    for i in range(por_telefono * len(TELEFONOS)):
        tecnico = TELEFONOS[i % len(TELEFONOS)][0]
        tipo = "instalacion" if i % 2 == 0 else "reparacion"
        cuerpo = {"tipo": tipo, "casa": 300 + i, "prioridad": "normal",
                  "ventana_inicio": manana.isoformat(timespec="minutes"),
                  "ventana_fin": (manana + timedelta(hours=3)).isoformat(timespec="minutes")}
        o = insistir(red, "POST", "/ordenes", json=cuerpo, headers={"Idempotency-Key": f"{corrida}-alta-{i}"}).json()
        for estado, extra in (("agendada", {}), ("asignada", {"tecnico": tecnico})):
            insistir(red, "POST", f"/ordenes/{o['orden']}/transiciones", json={"estado": estado, **extra},
                     headers={"Idempotency-Key": f"{corrida}-{estado}-{i}"})
        creadas.append(o["orden"])
    mostrar(f"Corrida {corrida}: el despacho creó y asignó {len(creadas)} órdenes "
            f"({por_telefono} por teléfono). Regla: {regla}.")

    # 2. Los teléfonos bajan su día (con señal, en la central) y salen a la calle.
    telefonos = [Telefono(t, n, corrida) for t, n in TELEFONOS]
    for tel in telefonos:
        while True:
            try:
                tel.bajar_ordenes(red)
                break
            except SinSenal:
                continue

    reasignada = None
    reloj = INICIO
    for tick in range(400):
        for k, tel in enumerate(telefonos):
            if rng.random() < 0.8:
                tel.trabajar(reloj)
            sin_senal = rng.random() < 0.35 or (conflicto and k == 0 and tick < 4)
            if conflicto and tick == 2 and reasignada is None:
                reasignada = tel_0_orden = telefonos[0].trabajo[0][0]
                insistir(red, "POST", f"/ordenes/{tel_0_orden}/transiciones",
                         json={"estado": "asignada", "tecnico": telefonos[1].tecnico, "motivo": "REASIGNADA"},
                         headers={"Idempotency-Key": f"{corrida}-reasigna"})
                mostrar(f"[{reloj:%H:%M}] el despacho reasigna {tel_0_orden} de {telefonos[0].nombre} a "
                        f"{telefonos[1].nombre}, mientras {telefonos[0].nombre} trabaja sin señal")
            if not sin_senal:
                try:
                    tel.bajar_ordenes(red)
                except SinSenal:
                    pass
                tel.sincronizar(red, regla, e)
        reloj += timedelta(minutes=10)
        if not any(t.ocupado() for t in telefonos) and (not conflicto or reasignada):
            break

    # 3. Verificación con una conexión sin cortes.
    todas = [o for o in cliente.get("/ordenes").json() if o["clave_idempotencia"] and o["clave_idempotencia"].startswith(corrida)]
    perdidas_ = [o["orden"] for o in todas if o["estado"] != "completada"]
    duplicadas = len(todas) - len({o["clave_idempotencia"] for o in todas})
    eventos_repetidos = 0
    for o in todas:
        estados = [x["estado"] for x in cliente.get(f"/ordenes/{o['orden']}/eventos").json()]
        eventos_repetidos += sum(estados.count(s) - 1 for s in PASOS if estados.count(s) > 1)
    resultado = dict(e, ordenes=len(todas), esperadas=len(creadas), no_completadas=perdidas_,
                     ordenes_duplicadas=duplicadas, eventos_duplicados=eventos_repetidos, minutos=int((reloj - INICIO).seconds / 60),
                     avisos=[a for t in telefonos for a in t.avisos])
    return resultado


def informe(r):
    print(f"\nEnvíos: {r['envios']}  (no salieron: {r['cortes']}; el servidor los recibió pero la respuesta se perdió: "
          f"{r['respuestas_perdidas']})")
    print(f"Cambios confirmados: {r['confirmados']}; de ellos, reenvíos que el servidor reconoció como repetidos: "
          f"{r['repetidas_reconocidas']}")
    print(f"Llegaron fuera de orden y se rechazaron (409) hasta que llegó el paso anterior: {r['fuera_de_orden']}")
    print(f"Conflictos con el despacho: {r['conflictos']}")
    for a in r["avisos"]:
        print(f"   aviso en el teléfono -> {a}")
    print("\nVerificación en el servidor:")
    print(f"  órdenes de esta corrida: {r['ordenes']} (se crearon {r['esperadas']})   duplicadas: {r['ordenes_duplicadas']}")
    print(f"  sin completar: {len(r['no_completadas'])}   eventos duplicados: {r['eventos_duplicados']}")
    ok = r["ordenes"] == r["esperadas"] and not r["no_completadas"] and r["ordenes_duplicadas"] == 0 and r["eventos_duplicados"] == 0
    print("  -> ninguna orden se perdió ni se duplicó" if ok else "  -> ¡ATENCIÓN: algo se perdió o se duplicó!")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", default="http://127.0.0.1:8000")
    ap.add_argument("--sin-servidor", action="store_true", help="corre la API dentro del script, con una base temporal")
    ap.add_argument("--regla", choices=["en-orden", "sin-orden"], default="en-orden")
    ap.add_argument("--cortes", type=float, default=0.3)
    ap.add_argument("--perdidas", type=float, default=0.15)
    ap.add_argument("--conflicto", action="store_true")
    ap.add_argument("--semilla", type=int, default=18)
    args = ap.parse_args()
    opciones = dict(semilla=args.semilla, cortes=args.cortes, perdidas=args.perdidas, regla=args.regla,
                    conflicto=args.conflicto)
    if args.sin_servidor:
        import os
        import warnings
        warnings.filterwarnings("ignore", message="Using `httpx` with `starlette.testclient`")
        from fastapi.testclient import TestClient
        with tempfile.TemporaryDirectory() as carpeta:
            os.environ["FSM_DB"] = str(Path(carpeta) / "simulacion.db")
            from api.app import app
            with TestClient(app) as cliente:
                ok = informe(simular(cliente, **opciones))
    else:
        import httpx
        with httpx.Client(base_url=args.url, timeout=10) as cliente:
            ok = informe(simular(cliente, **opciones))
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
