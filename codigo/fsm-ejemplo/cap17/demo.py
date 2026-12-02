"""Capítulo 17: recorre la API paso a paso y muestra lo que responde.

Uso: en una terminal levanta la API y en otra corre este script (desde la carpeta fsm-ejemplo):
    python -m uvicorn api.app:app --port 8000
    python -m cap17.demo
"""
import argparse
import json
from datetime import datetime, timedelta

import httpx

import comun  # noqa: F401  (acentos bien en cualquier terminal)


def mostrar(titulo, r):
    print(f"\n--- {titulo}\n{r.request.method} {r.request.url.path}  ->  {r.status_code}")
    datos = r.json()
    importa = ("orden", "estado", "tecnico", "version", "serial_instalado", "repetida",
               "error", "detalle", "estado_actual", "permitidas")
    print(json.dumps({k: datos[k] for k in importa if datos.get(k) is not None}, ensure_ascii=False))
    return datos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://127.0.0.1:8000")
    args = ap.parse_args()
    manana = (datetime.now() + timedelta(days=1)).replace(hour=8, minute=0, second=0, microsecond=0)
    with httpx.Client(base_url=args.url, timeout=10) as api:
        o = mostrar("Crear una instalación en la casa 301 (con clave de idempotencia)", api.post(
            "/ordenes", headers={"Idempotency-Key": f"demo-{datetime.now():%H%M%S}"},
            json={"tipo": "instalacion", "casa": 301, "ventana_inicio": manana.isoformat(timespec="minutes"),
                  "ventana_fin": (manana + timedelta(hours=3)).isoformat(timespec="minutes")}))
        orden = o["orden"]

        def mover(estado, titulo, **datos):
            return mostrar(titulo, api.post(f"/ordenes/{orden}/transiciones", json={"estado": estado, **datos}))

        mover("agendada", "Agendar")
        mover("asignada", "Asignar a Marta (T02)", tecnico="T02")
        mover("completada", "Cerrar una orden que nunca pasó por «en sitio»", tecnico="T02", serial_instalado="EJMP0004A1C2")
        mover("en_camino", "Marta sale", tecnico="T02")
        mover("en_sitio", "Marta llega", tecnico="T02")
        mover("completada", "Cerrar sin el serial de la ONT", tecnico="T02")
        mover("completada", "Cerrar con el serial", tecnico="T02", serial_instalado="EJMP0004A1C2")
        historia = api.get(f"/ordenes/{orden}/eventos").json()
        print("\n--- La historia de la orden")
        for e in historia:
            print(f"   {e['momento']}  {e['estado_anterior'] or '':<10} -> {e['estado']:<10} {e['tecnico'] or ''}")
        bandeja = api.get("/bandeja").json()
        print(f"\n--- Bandeja de salida: {len(bandeja)} mensajes pendientes")
        for m in bandeja[-5:]:
            print(f"   {m['destino']:<4} {m['tipo']}")
        print(f"\nPublicados: {api.post('/bandeja/publicar').json()['publicados']}")


if __name__ == "__main__":
    main()
