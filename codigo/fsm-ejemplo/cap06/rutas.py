"""Capítulo 06: ruteo de vehículos con ventanas de tiempo (VRPTW) con OR-Tools.

Uso (desde la carpeta fsm-ejemplo):
    python -m cap06.rutas                          (4 técnicos, las 30 visitas del martes 10 de noviembre)
    python -m cap06.rutas --segundos 1 5 20        (compara tiempos de búsqueda)
    python -m cap06.rutas --tecnicos 6             (con más técnicos)
    python -m cap06.rutas --rutas                  (además, muestra la ruta de cada técnico)

El problema: cada técnico sale de la central Norte a la hora de su turno, visita sus casas y vuelve.
  - Cada visita tiene una ventana de cita (hay que LLEGAR dentro de ella) y una duración según su tipo.
  - Cada visita pide una habilidad: solo la pueden hacer los técnicos que la tienen.
  - Los tiempos de viaje salen de la distancia «por las calles» (Manhattan) a 20 km/h.
  - Si una visita no cabe, el solver puede dejarla afuera pagando una multa grande: esa es una
    «cita incumplida». Lo que se minimiza son los metros manejados más esas multas.
  - Para simplificar no hay almuerzo ni regreso a la bodega a media mañana (ver «Qué observar»).
"""
import argparse
import time as reloj

from ortools.constraint_solver import pywrapcp, routing_enums_pb2

from comun import CENTRAL_NORTE, leer, leer_turno, metros, minutos_viaje
from modelo.tipos import TIPOS

ORDEN_TECNICOS = ["T01", "T02", "T07", "T08", "T04", "T06", "T03", "T05"]
MULTA_CITA = 1_000_000          # en «metros»: dejar una cita afuera cuesta como manejar 1000 km


def armar(dia, n_tecnicos):
    o = leer("ordenes.csv")
    o = o[o.ventana_inicio.dt.date.astype(str) == dia]
    o = o.merge(leer("casas.csv")[["casa", "lat", "lon"]], on="casa").reset_index(drop=True)
    t = leer("tecnicos.csv").set_index("id").loc[ORDEN_TECNICOS[:n_tecnicos]].reset_index()
    puntos = [CENTRAL_NORTE] + list(zip(o.lat, o.lon))
    dist = [[int(metros(*a, *b)) for b in puntos] for a in puntos]
    viaje = [[int(round(minutos_viaje(*a, *b))) for b in puntos] for a in puntos]
    servicio = [0] + [TIPOS[x].duracion_min for x in o.tipo]
    ventanas = [(0, 24 * 60)] + [(v.hour * 60 + v.minute, f.hour * 60 + f.minute)
                                 for v, f in zip(o.ventana_inicio, o.ventana_fin)]
    return o, t, dist, viaje, servicio, ventanas


def resolver(datos, segundos, busqueda=True):
    o, t, dist, viaje, servicio, ventanas = datos
    n, v = len(dist), len(t)
    gestor = pywrapcp.RoutingIndexManager(n, v, 0)
    modelo = pywrapcp.RoutingModel(gestor)

    def costo(i, j):
        return dist[gestor.IndexToNode(i)][gestor.IndexToNode(j)]
    modelo.SetArcCostEvaluatorOfAllVehicles(modelo.RegisterTransitCallback(costo))

    def tiempo(i, j):            # lo que tarda en salir de i (su trabajo) y llegar a j
        a, b = gestor.IndexToNode(i), gestor.IndexToNode(j)
        return servicio[a] + viaje[a][b]
    tiempo_cb = modelo.RegisterTransitCallback(tiempo)
    modelo.AddDimension(tiempo_cb, 180, 24 * 60, False, "Tiempo")   # hasta 3 h de espera
    dim = modelo.GetDimensionOrDie("Tiempo")

    for nodo in range(1, n):
        indice = gestor.NodeToIndex(nodo)
        dim.CumulVar(indice).SetRange(*ventanas[nodo])
        habilidad = TIPOS[o.tipo[nodo - 1]].habilidad
        pueden = [k for k, h in enumerate(t.habilidades) if habilidad in h.split(";")]
        modelo.VehicleVar(indice).SetValues([-1] + pueden)              # -1: la visita queda afuera
        modelo.AddDisjunction([indice], MULTA_CITA)                      # se puede dejar afuera, con multa
    for k, turno in enumerate(t.turno):
        _, entrada, salida = leer_turno(turno)
        dim.CumulVar(modelo.Start(k)).SetRange(entrada.hour * 60, salida.hour * 60)
        dim.CumulVar(modelo.End(k)).SetRange(entrada.hour * 60, salida.hour * 60)

    p = pywrapcp.DefaultRoutingSearchParameters()
    p.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    if busqueda:
        p.local_search_metaheuristic = routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
        p.time_limit.FromMilliseconds(int(segundos * 1000))
    inicio = reloj.perf_counter()
    sol = modelo.SolveWithParameters(p)
    tardo = reloj.perf_counter() - inicio
    if sol is None:
        raise SystemExit("OR-Tools no encontró ninguna solución")

    rutas, km = [], 0
    for k in range(v):
        i, paradas = modelo.Start(k), []
        while not modelo.IsEnd(i):
            j = sol.Value(modelo.NextVar(i))
            km += dist[gestor.IndexToNode(i)][gestor.IndexToNode(j)] / 1000
            nodo = gestor.IndexToNode(i)
            if nodo:
                paradas.append((o.orden[nodo - 1], o.tipo[nodo - 1], int(o.casa[nodo - 1]),
                                sol.Value(dim.CumulVar(i)), ventanas[nodo]))
            i = j
        rutas.append((t.id[k], t.nombre[k], paradas, sol.Value(dim.CumulVar(i))))
    afuera = [o.orden[gestor.IndexToNode(i) - 1] for i in range(modelo.Size())
              if not modelo.IsStart(i) and sol.Value(modelo.NextVar(i)) == i]
    return dict(km=round(km, 1), incumplidas=afuera, rutas=rutas, segundos=round(tardo, 1))


def hhmm(m):
    return f"{m // 60:02d}:{m % 60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dia", default="2026-11-10")
    ap.add_argument("--tecnicos", type=int, default=4)
    ap.add_argument("--segundos", type=float, nargs="+", default=[1, 5, 20])
    ap.add_argument("--rutas", action="store_true", help="muestra la ruta de cada técnico de la última corrida")
    args = ap.parse_args()
    datos = armar(args.dia, args.tecnicos)
    o, t = datos[0], datos[1]
    print(f"{args.dia}: {len(o)} visitas, {len(t)} técnicos ({', '.join(t.nombre)}).\n")
    print(f"{'búsqueda':<26}{'km':>7}{'citas incumplidas':>20}")
    corridas = [("solo la primera solución", None)] + [(f"{s:g} s de búsqueda local", s) for s in args.segundos]
    for nombre, s in corridas:
        r = resolver(datos, s or 0, busqueda=s is not None)
        print(f"{nombre:<26}{r['km']:>7}{len(r['incumplidas']):>20}")
    if r["incumplidas"]:
        print("\nQuedan afuera (última corrida): " + ", ".join(r["incumplidas"]))
    if args.rutas:
        for tid, nombre, paradas, vuelta in r["rutas"]:
            print(f"\n{tid} {nombre}: {len(paradas)} visitas, vuelve a la central a las {hhmm(vuelta)}")
            for orden, tipo, casa, llega, (a, b) in paradas:
                print(f"   llega {hhmm(llega)}  {orden}  {tipo:<12} casa {casa:<4} cita {hhmm(a)}-{hhmm(b)}")


if __name__ == "__main__":
    main()
