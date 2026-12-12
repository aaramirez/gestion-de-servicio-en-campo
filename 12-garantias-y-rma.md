---
titulo: "Garantías: del equipo, de la mano de obra y el reclamo al fabricante"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 12 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Garantías: del equipo, de la mano de obra y el reclamo al fabricante

*Cuando una casa vuelve a fallar, alguien paga la visita y el equipo. Este capítulo muestra cómo un FSM decide si la visita está en garantía, a quién se le carga y cómo viaja la ONT fallada hasta el fabricante y de vuelta.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html.

Diez de abril, ocho y media de la mañana. Ismael, el despachador de la central Norte, tiene en la bandeja una reparación nueva: la casa 333 de Las Acacias se quedó sin servicio anoche. La app le muestra algo que hace un año no mostraba: «Instalada hace 20 días por Cuadrillas del Valle. Posible garantía de mano de obra».

Ismael le asigna la orden a Raúl. A las once, Raúl llega, mide en la roseta y encuentra el problema en un minuto: el conector de la acometida quedó sucio y mal armado, con polvo en la punta. Lo rehace, mide −21,5 dBm y cierra con el código de causa `INST-CONECTOR-SUCIO`. Con ese cierre, el FSM confirma la garantía: la visita no le cuesta nada a la clienta, pero tampoco a Fibra Ejemplo. Se le carga a Cuadrillas del Valle, que hizo la instalación, y va a aparecer como un descuento en su liquidación del mes.

La misma semana, Marta cubre una guardia en un barrio vecino de la central Norte, encendido mucho antes que Las Acacias, y cambia una ONT que se apagó y no volvió a encender. El código de causa es `EQUIPO-ONT-FALLA`, falla del equipo. Esa ONT lleva 18 meses instalada y el fabricante cubre doce: ya no está en garantía. Paga el operador.

Dos fallas, dos respuestas distintas, y en las dos la decisión salió de los datos de la orden original. Este capítulo cuenta cómo se toma esa decisión, qué cambia en la orden cuando hay garantía y cómo se devuelve al fabricante el equipo que falló.

## La garantía del electrodoméstico

> **Imagínalo así.** Compras una lavadora y te la instala un técnico de la tienda. Si a los seis meses el motor se quema, responde el fabricante: es el aparato. Si a la semana gotea porque la manguera quedó floja, responde el instalador: es cómo la dejó. Si la inundas porque metiste una alfombra que no correspondía, no responde nadie más que tú. Y para saber cuál de los tres casos es, el servicio técnico pregunta siempre lo mismo: cuándo la compraste, quién la instaló y qué tiene.

En un operador pasa exactamente lo mismo, con una diferencia: la ONT no es del cliente. En casi todos los planes residenciales el equipo se entrega en **comodato** (*equipment on loan*): sigue siendo del operador, y el cliente lo usa mientras tenga el servicio. Por eso la garantía, en el día a día, no es una conversación con el cliente sino entre empresas: el operador, el contratista que instaló y el fabricante del equipo.

El cliente sí entra en un caso: cuando la falla la causó él. Ahí el operador puede decidir cobrar el latiguillo o el equipo, o no hacerlo. Esa decisión es comercial y se toma en el CRM, como se verá al final.

## Garantía del equipo y garantía de la mano de obra

Hay dos garantías, con dos relojes distintos.

La **garantía del equipo** (*equipment warranty*, *hardware warranty*) la da el **fabricante** (*manufacturer*) y cubre las fallas del aparato: una ONT que no enciende, una fuente que se quema, un puerto óptico que deja de transmitir. En Fibra Ejemplo, el contrato con los fabricantes de las ONT de las marcas A, B y C dice que cubren **365 días desde la instalación**. No todos los contratos cuentan igual: muchos fabricantes cuentan el plazo desde que entregan el lote, y entonces una ONT que pasó seis meses en un estante ya gastó seis meses de garantía antes de llegar a una casa. Fibra Ejemplo negoció contar desde la instalación, y por eso necesita la fecha de cierre de cada orden.

La **garantía de la mano de obra** (*workmanship warranty*) la da **quien hizo el trabajo** y cubre lo que quedó mal hecho: un conector sucio o mal armado, una acometida tensada o mal fijada, una roseta floja, un equipo mal ubicado. En Fibra Ejemplo son **30 días corridos desde el cierre de la instalación**. Si el trabajo lo hizo Cuadrillas del Valle, el contrato dice que la visita para corregirlo la paga el contratista. Si lo hizo un técnico propio, como Jorge o Marta, la paga el operador, pero cuenta en el puntaje de calidad del técnico (capítulo [Auditoría de calidad](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html)).

Las dos tienen **exclusiones** (*exclusions*), las situaciones que no cubren aunque estén dentro del plazo:

- **Daño del cliente o de terceros**: el latiguillo pisado bajo el sillón, la ONT que se cayó, el perro que mordió la acometida.
- **Causas externas**: un rayo o una sobretensión, una inundación, un poste derribado por un camión. Muchos contratos de fabricante las llaman **fuerza mayor** (*force majeure*).
- **Equipo manipulado**: la etiqueta de la serie adulterada o arrancada, la carcasa abierta.
- **Fallas de la red del operador**: la tarjeta 5 de la `OLT-NORTE-1` que se cae un domingo no es culpa del instalador ni del fabricante de la ONT.

*Diagrama: **Dos relojes que arrancan el mismo día.** Una línea de tiempo de un año y medio para la ONT de la casa 333, instalada por Cuadrillas del Valle el 21 de marzo de 2026. Los dos relojes empiezan ese día, el día 0. Arriba, el reloj del fabricante: cubre 365 días, hasta el 21 de marzo de 2027. Abajo, el reloj de la mano de obra: cubre 30 días, hasta el 20 de abril. Una marca naranja en el 10 de abril, día 20, cae dentro de los dos relojes: el código de causa decide cuál aplica. Debajo, punteado, cómo se vería el reloj del fabricante si contara desde la entrega del lote: empezaría antes y vencería antes. Abajo, las cuatro exclusiones, que no cubre ningún reloj.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-diagrama-1))

Los plazos de este capítulo son los de Fibra Ejemplo, elegidos para el curso. Cada operador negocia los suyos: hay fabricantes que dan doce meses, otros que dan treinta y seis, y contratos de mano de obra de treinta, sesenta o ciento ochenta días. Lo que no cambia es la estructura: **un reloj por responsable, cada uno con su fecha de inicio, y el código de causa como llave.**

## Cómo se determina: cuatro datos de la orden original

Cuando llega una reparación, el FSM no tiene que preguntarle nada al cliente para saber si puede ser garantía. Le basta con buscar la orden original de esa casa y leer cuatro datos:

1. **La fecha de cierre de la instalación.** Arranca los dos relojes, el de la mano de obra y el del equipo. Sale de la historia de estados de la orden, del momento en que pasó a completada (capítulo [El ciclo de vida de la orden](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html)).
2. **El serial instalado.** Con él se sabe qué equipo es, de qué fabricante y de qué lote, que es a quien se le reclama. Si el serial está mal registrado, como en la casa 231, la garantía se reclama sobre el equipo equivocado.
3. **El técnico y la empresa que hicieron la instalación.** Dicen a quién se le carga la mano de obra.
4. **El código de causa de la orden nueva.** Dice qué falló: el equipo, la instalación, la casa del cliente, la red o nada. Lo pone el técnico que repara al cerrar, con el catálogo del capítulo [Cierre y códigos](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html).

Los tres primeros están en la orden original y se conocen apenas entra el reclamo; el cuarto se conoce recién al cerrar la reparación. Por eso la garantía se decide dos veces: **al abrir**, como «posible garantía», para darle prioridad y avisar al responsable; y **al cerrar**, con el código de causa, como garantía confirmada o descartada.

*Diagrama: **El árbol de la garantía.** Arriba, la orden de reparación cerrada con su código de causa. Cinco ramas, una por familia de causa. `EQUIPO`: ¿pasaron 365 días o menos desde la instalación? Si sí, garantía del equipo y RMA al fabricante; si no, paga el operador. `INST` (instalación): ¿pasaron 30 días o menos desde la instalación? Si sí, garantía de mano de obra, que se carga al contratista o, si fue un técnico propio, la absorbe el operador y cuenta en su calidad; si no, paga el operador. `CASA` (casa del cliente): sin garantía, el CRM decide si se cobra. `RED` (red del operador): sin garantía, paga el operador. `SIN-FALLA` (sin falla encontrada): sin garantía, paga el operador y la casa queda en observación.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-diagrama-2))

## Quién paga

Con los cuatro datos, la respuesta cabe en una tabla. Es la que el FSM de Fibra Ejemplo tiene escrita como reglas:

| Causa de la orden nueva | Dentro del plazo | Garantía | La visita la paga | El equipo lo repone |
|---|---|---|---|---|
| Equipo (`EQUIPO-…`) | 365 días desde la instalación | del equipo | el operador | el fabricante, con un RMA |
| Equipo (`EQUIPO-…`) | fuera de plazo | ninguna | el operador | el operador |
| Instalación (`INST-…`), contratista | 30 días desde la instalación | de mano de obra | Cuadrillas del Valle | — |
| Instalación (`INST-…`), técnico propio | 30 días desde la instalación | de mano de obra | el operador (cuenta en calidad) | — |
| Instalación (`INST-…`) | fuera de plazo | ninguna | el operador | — |
| Casa del cliente (`CASA-…`) | cualquiera | ninguna | el operador; el CRM decide si cobra | el CRM decide |
| Red (`RED-…`) o sin falla (`SIN-FALLA`) | cualquiera | ninguna | el operador | — |

Fíjate en la segunda fila con atención: **cuando la garantía del equipo vence, la paga el operador, no el cliente.** El cliente tiene la ONT en comodato y su contrato dice que el operador le mantiene el servicio. Y en la primera, aunque el fabricante reponga la ONT, la visita sigue siendo del operador: los fabricantes reponen equipos, no pagan técnicos.

Abre las órdenes de seis casas de Las Acacias y mira cómo cambia la respuesta al mover un solo dato.

> **Laboratorio interactivo: ¿Está en garantía?**
>
> Elige una de las seis reparaciones de Las Acacias. Mira en la línea de tiempo cuándo se instaló, hasta cuándo corre cada reloj y cuándo falló. Mueve la fecha de la falla, cambia la causa o quién hizo la instalación, y mira qué garantía aplica, quién paga la visita, quién repone el equipo y a quién se le carga.
>
> Reglas de Fibra Ejemplo: equipo 365 días y mano de obra 30 días, los dos desde el cierre de la instalación (el día 0), con el último día incluido.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-lab-1

Las reglas se escriben una vez y se prueban con los casos límite. El caso límite de cualquier garantía es el día exacto en que vence: ¿la acometida que falla el día 30 está cubierta? Si el contrato no lo dice, la discusión con el contratista va a durar más que la reparación. En Fibra Ejemplo el contrato dice «el día de la instalación es el día 0 y el día 30 todavía está cubierto», y el código tiene que decir lo mismo.

### Práctica (en la terminal): Las reglas de garantía en Python, con pruebas

Vas a escribir las reglas de garantía de Fibra Ejemplo como una función y a probarlas con **pytest**, la herramienta de pruebas más usada en Python, sobre los casos límite. Necesitas Python 3.11 o más nuevo. Crea una carpeta vacía, instala pytest y guarda ahí los dos archivos de abajo. La solución completa, con más casos, está en la carpeta `cap12` del código de ejemplo del curso (`fsm-ejemplo.zip`).

```
python -m pip install pytest
python -m pytest -q
```

Primer archivo, `garantia.py`:

```
"""Reglas de garantía de Fibra Ejemplo: del equipo (fabricante) y de la mano de obra (quien instaló)."""
from dataclasses import dataclass
from datetime import date

PLAZO_EQUIPO = 365        # días desde la instalación
PLAZO_MANO_DE_OBRA = 30   # días desde la instalación

@dataclass
class Instalacion:
    cierre: date          # día en que se cerró la orden de instalación (día 0)
    empresa: str          # "propio" o "Cuadrillas del Valle"
    serial: str

@dataclass
class Decision:
    garantia: str         # "equipo", "mano de obra" o "ninguna"
    cargo: str            # a quién se carga el costo

def dentro_del_plazo(desde: date, hasta: date, plazo: int) -> bool:
    """El día 0 es el día de inicio; el último día cubierto es el día `plazo`."""
    return 0 <= (hasta - desde).days <= plazo

def decidir(inst: Instalacion, falla: date, causa: str) -> Decision:
    familia = causa.split("-")[0]
    if familia == "EQUIPO":
        if dentro_del_plazo(inst.cierre, falla, PLAZO_EQUIPO):
            return Decision("equipo", "fabricante")
        return Decision("ninguna", "operador")
    if familia == "INST":
        if dentro_del_plazo(inst.cierre, falla, PLAZO_MANO_DE_OBRA):
            quien = "operador" if inst.empresa == "propio" else inst.empresa
            return Decision("mano de obra", quien)
        return Decision("ninguna", "operador")
    if familia == "CASA":
        return Decision("ninguna", "cliente (lo decide el CRM)")
    return Decision("ninguna", "operador")    # RED y SIN-FALLA
```

Segundo archivo, `test_garantia.py`:

```
from datetime import date, timedelta

from garantia import Instalacion, decidir

CDV = Instalacion(cierre=date(2026, 3, 21), empresa="Cuadrillas del Valle", serial="EJMP0005B53B")
PROPIO = Instalacion(cierre=date(2026, 3, 21), empresa="propio", serial="EJMP0009B433")

def test_conector_a_los_20_dias_lo_paga_el_contratista():
    d = decidir(CDV, date(2026, 4, 10), "INST-CONECTOR-SUCIO")
    assert (d.garantia, d.cargo) == ("mano de obra", "Cuadrillas del Valle")

def test_el_dia_30_todavia_cubre():
    d = decidir(CDV, CDV.cierre + timedelta(days=30), "INST-ACOMETIDA-MAL-FIJADA")
    assert d.garantia == "mano de obra"

def test_el_dia_31_ya_no_cubre():
    d = decidir(CDV, CDV.cierre + timedelta(days=31), "INST-ACOMETIDA-MAL-FIJADA")
    assert (d.garantia, d.cargo) == ("ninguna", "operador")

def test_tecnico_propio_lo_paga_el_operador():
    d = decidir(PROPIO, date(2026, 4, 10), "INST-CONECTOR-SUCIO")
    assert (d.garantia, d.cargo) == ("mano de obra", "operador")

def test_ont_con_18_meses_ya_no_la_cubre_el_fabricante():
    vieja = Instalacion(cierre=date(2025, 4, 2), empresa="propio", serial="EJMP0001C3F7")
    d = decidir(vieja, date(2026, 10, 5), "EQUIPO-ONT-FALLA")   # 551 días instalada
    assert (d.garantia, d.cargo) == ("ninguna", "operador")

def test_dia_365_y_366_del_equipo():
    assert decidir(CDV, CDV.cierre + timedelta(days=365), "EQUIPO-ONT-ALIMENTACION").cargo == "fabricante"
    assert decidir(CDV, CDV.cierre + timedelta(days=366), "EQUIPO-ONT-ALIMENTACION").cargo == "operador"

def test_dano_del_cliente_no_es_garantia():
    d = decidir(CDV, date(2026, 6, 2), "CASA-LATIGUILLO-DANADO")
    assert d.garantia == "ninguna" and d.cargo.startswith("cliente")

def test_sin_falla_encontrada_lo_absorbe_el_operador():
    assert decidir(CDV, date(2026, 4, 1), "SIN-FALLA").cargo == "operador"

def test_una_falla_antes_del_cierre_no_es_garantia():
    assert decidir(CDV, date(2026, 3, 20), "INST-CONECTOR-SUCIO").garantia == "ninguna"
```

1. Corre `python -m pytest -q` y confirma que pasan las nueve pruebas.
2. Cambia en `dentro_del_plazo` el `<=` por `<` y vuelve a correr las pruebas.
3. Agrega una prueba para la ONT del barrio vecino, instalada el 2 de abril de 2025: una falla `EQUIPO-ONT-FALLA` el 2 de abril de 2026 y otra el 3 de abril de 2026.
4. Corre la solución del curso desde la carpeta `fsm-ejemplo`, que aplica las mismas reglas a las reparaciones de noviembre de Las Acacias:

```
python -m pytest cap12 -v
python -m cap12.garantias
```

**Qué observar:** con `<=`, el día 30 está cubierto y el 31 no; con `<`, fallan las pruebas del día 30 y del día 365, y nada más cambia. Ese único carácter es la diferencia entre lo que firmó el contrato y lo que hace el sistema, y una prueba con el día exacto es la única forma de verlo antes de que lo vea el contratista. En el paso 3, la ONT del barrio vecino queda fuera por un día: el 2 de abril de 2026 es el día 365 y todavía estaba cubierta; el 3 ya no. En el paso 4, siete reparaciones de noviembre por causas de instalación llegan los días 31 y 32: por uno o dos días, las paga Fibra Ejemplo y no el contratista. Y 29 órdenes abiertas como reparación común tenían, según la regla del equipo, que reclamarse al fabricante: sin las reglas escritas, el operador las habría pagado.

## La orden de garantía

Cuando el FSM detecta una posible garantía, la orden de reparación cambia de tipo: pasa a ser una **orden de garantía** (*warranty work order*). El trabajo en la casa es el mismo (el capítulo [Tipos de orden](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html) lo dice así: el mismo trabajo, otro dueño del costo), pero cambian cuatro cosas:

- **La prioridad.** Una falla que el cliente no causó y que vuelve a los pocos días de instalar es la peor experiencia posible. Fibra Ejemplo le da a la garantía la misma prioridad que a un cliente sin servicio por avería, y la agenda en la primera ventana libre (capítulo [Agenda y capacidad](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)).
- **El costo para el cliente es cero.** Ninguna garantía se le cobra al cliente, y la orden lleva esa marca para que nadie la facture por error.
- **El vínculo con la orden original.** La orden de garantía apunta a la instalación que la originó. Ese vínculo es el que usan después la reincidencia (capítulo [Reincidencias](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html)) y la liquidación del contratista (capítulo [Causa raíz y contratistas](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html)).
- **El cargo al responsable.** Al cerrar, con la garantía confirmada, el FSM genera un cargo: a Cuadrillas del Valle en su liquidación, al fabricante a través del RMA, o a ninguno si la absorbe el operador.

Hay una trampa que conviene ver de frente: **quien repara una garantía de otro tiene un incentivo para culpar al instalador**, y el instalador, para culpar al cliente. Por eso la orden de garantía pide más evidencia que una reparación común: la foto del conector o de la acometida antes de rehacerla, la medición en la roseta antes y después, y la foto del equipo con su etiqueta. Con esa evidencia, el contratista puede revisar el cargo y, si no está de acuerdo, **disputarlo**: la orden queda marcada, Leonor revisa las fotos y decide. El capítulo [Auditoría de calidad](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html) cuenta cómo se revisan esas fotos.

*Diagrama: **Una orden de garantía de punta a punta.** Cinco participantes: el CRM, el FSM, la app de Raúl, el contratista y el ERP; el tiempo corre hacia abajo. ① La clienta de la casa 333 reclama y el CRM crea el caso y pide una visita. ② El FSM busca la orden original, ve que tiene 20 días y que la hizo Cuadrillas del Valle, y crea una orden de garantía con prioridad alta y costo cero para el cliente. ③ El FSM avisa al contratista: «posible garantía de su instalación». ④ Raúl repara, fotografía el conector y cierra con `INST-CONECTOR-SUCIO`. ⑤ El FSM confirma la garantía y avisa al CRM que el servicio volvió. ⑥ El FSM agrega el cargo a la liquidación de Cuadrillas del Valle. ⑦ A fin de mes, la liquidación viaja al ERP, que descuenta el cargo de la factura del contratista. A la derecha, las tres fases: abrir como posible garantía, reparar con evidencia y cargar al responsable.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-diagrama-3))

## El RMA: devolver el equipo fallado al fabricante

Cuando la garantía es del equipo, falta la segunda mitad: que el fabricante reponga la ONT. El proceso se llama **RMA** (*Return Merchandise Authorization*, autorización de devolución de mercadería), porque empieza con un permiso: el fabricante no acepta cajas que lleguen sin aviso. Tiene seis pasos.

1. **Se junta el lote.** Las ONT que fallaron en garantía vuelven de las casas como cualquier equipo retirado (capítulo [Inventario en campo](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)) y pasan por el taller, que confirma la falla. No se mandan de a una: se acumulan hasta armar un **lote de devolución** por fabricante, una vez por mes o cuando se llega a una cantidad.
2. **Se pide la autorización.** El operador manda al fabricante la lista de series con la falla de cada una. El fabricante revisa que estén en plazo y responde con un **número de RMA**, que identifica el envío.
3. **Se envía.** Las ONT viajan con el número de RMA en la caja y en la guía. En el inventario, cada serie pasa a la ubicación «con el fabricante», con el número de RMA como documento.
4. **El fabricante prueba.** Algunas ONT fallan de verdad; otras no tienen nada. A estas últimas se les dice **sin falla encontrada** (*No Fault Found*, NFF): el fabricante las devuelve y, según el contrato, cobra la prueba.
5. **El fabricante repone.** Por cada falla confirmada manda una ONT nueva o reparada, o da un **crédito** (*credit note*) para la próxima compra. Las series nuevas entran a la bodega como cualquier recepción.
6. **Se cierra el RMA.** Cuando vuelven todas las series (reemplazadas, devueltas sin falla o rechazadas por estar fuera de plazo), el RMA se cierra y el ERP registra el crédito o el costo.

Dos variantes cambian mucho los números. En el **reemplazo anticipado** (*advance replacement*), el fabricante manda los reemplazos apenas recibe la autorización, sin esperar a probar las fallas; cuesta más, pero el operador no tiene que comprar ONT de más para cubrir el hueco. Y la falla al instalar, la ONT que no enciende en la primera visita, se llama **DOA** (*Dead On Arrival*, muerta al llegar): los contratos suelen tratarla aparte, con reemplazo inmediato y sin discusión.

*Diagrama: **El viaje de una ONT fallada, en días.** Una línea de tiempo horizontal con siete tramos de colores, de la casa del cliente al fabricante y de vuelta a la bodega: por devolver en la camioneta (5 días), prueba en el taller (3), espera hasta que se arma el lote mensual (15 en promedio), tránsito al fabricante (7), prueba y reemplazo del fabricante (45), tránsito de vuelta (7) y recepción en bodega. Total: unos 82 días. Debajo, la misma línea con reemplazo anticipado: el tramo del fabricante se salta y el total baja a unos 37 días. Abajo a la derecha, la cuenta del stock inmovilizado: 20 ONT falladas por mes por 82 días son unas 55 ONT que siempre están en algún punto del viaje.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-diagrama-4))

¿Por qué importan tanto los días? Por una cuenta sencilla que se conoce como la **ley de Little** (*Little's law*): las unidades que hay en un proceso son las que entran por unidad de tiempo multiplicadas por el tiempo que pasa cada una adentro. Si a Fibra Ejemplo le fallan 20 ONT en garantía por mes y cada una tarda 82 días en volver como reemplazo, en todo momento hay unas 55 ONT en el viaje. Son 55 ONT que el operador tuvo que comprar de más para que las camionetas no se queden sin equipos. Mira qué pasa al mover cada tramo.

> **Laboratorio interactivo: El viaje del RMA**
>
> Mueve cuántas ONT fallan por mes en garantía, cada cuánto se arma el lote, cuántos días tarda el fabricante y qué parte vuelve sin falla encontrada. Activa el reemplazo anticipado. Mira cuánto dura el viaje, cuántas ONT quedan inmovilizadas en todo momento y cuánto dinero representan.
>
> Valores de ejemplo: 5 días en la camioneta, 3 en el taller, 7 de tránsito de ida y 7 de vuelta, ONT nueva US$ 40, prueba sin falla encontrada US$ 6 por equipo. Sin la prueba del taller, el doble de equipos vuelve sin falla.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-lab-2

En el FSM, el RMA es sobre todo un **estado del serial**: «en RMA, con el fabricante, número tal». Lo que el FSM tiene que garantizar es que ninguna serie se pierda en el camino y que la que vuelve como reemplazo entre al stock con su serie nueva, sin heredar la historia de la vieja. El seguimiento del envío, el crédito y la conciliación con la factura del fabricante son del ERP.

> **Un caso real.** Un operador FTTH de la región notó que su stock de ONT nuevas se acababa antes de lo previsto aunque las instalaciones no crecían. Al revisar, encontró varios cientos de equipos en «devolución al fabricante» desde hacía meses: los lotes se armaban cuando alguien se acordaba, y algunos esperaban en la bodega la autorización que nadie había pedido. Además, casi un tercio de las ONT devueltas volvía como «sin falla encontrada», con un cargo por la prueba. Hizo dos cambios: el lote se arma solo cada quince días, con la solicitud de autorización automática, y ninguna ONT entra al lote sin pasar antes la prueba del taller. El stock inmovilizado bajó a menos de la mitad, y los cargos por equipos sin falla casi desaparecieron.

## La decisión ante el cliente y el registro contable

Dos partes de la garantía no son del FSM, y aquí solo se nombran.

**La decisión ante el cliente es del CRM.** Si la causa fue un daño del cliente, cobrarle o no el latiguillo, el equipo o la visita es una decisión comercial que depende de su historia, de su plan y de la política del operador. Cuando la luz roja de Carmen resultó ser el latiguillo pisado bajo el sillón, el FSM cerró con `CASA-LATIGUILLO-DANADO` y el CRM decidió no cobrarle: era una clienta con un año sin reclamos y un latiguillo cuesta menos que la llamada. Esa conversación y sus reglas están en [Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html).

**El registro contable del reclamo es del ERP.** El crédito del fabricante, el descuento en la factura del contratista y el costo de las garantías que absorbe el operador son asientos contables, y muchas empresas guardan además una **provisión de garantías** (*warranty provision*), un monto reservado para las que van a llegar. Todo eso se cuenta en [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html). El FSM le entrega los datos: qué orden, qué serie, qué causa y a quién se cargó.

> **En la práctica.** Las garantías se pierden por datos, no por discusiones. Un serial mal registrado hace que se reclame la ONT equivocada; una fecha de cierre que se cambió a mano mueve el reloj de la mano de obra; un código de causa genérico no deja decidir. Antes de discutir con un contratista o un fabricante, conviene revisar que la orden original tenga los cuatro datos bien puestos. Y para la operación diaria hay un indicador simple que vale la pena mirar cada mes: qué parte de las reparaciones de los primeros 30 días terminó como garantía confirmada. Si es muy baja, o se instala muy bien o alguien está eligiendo causas que no la disparan.

La regla con la que termina este capítulo es la de la tabla: **la garantía se decide con los datos de la orden original (serial, fecha, técnico y causa); sin ellos, siempre paga el operador.**

### Pruébate

- **¿Qué diferencia hay entre la garantía del equipo y la de la mano de obra?**
  Respuesta: La del equipo la da el fabricante y cubre fallas del aparato; la de la mano de obra la da quien hizo el trabajo y cubre lo que quedó mal instalado. Tienen relojes distintos: en Fibra Ejemplo, 365 días y 30 días, los dos contados desde el cierre de la instalación.
- **Si un contrato cuenta la garantía del equipo desde la entrega del lote y no desde la instalación, ¿qué pasa con una ONT que pasó ocho meses en la bodega?**
  Respuesta: Que ya gastó ocho meses de garantía antes de instalarse: con un plazo de doce meses, en la casa le quedan solo cuatro.
- **Cuadrillas del Valle instaló una casa y a los 25 días falla la acometida mal fijada. ¿Quién paga la visita y qué paga el cliente?**
  Respuesta: La paga Cuadrillas del Valle, porque es garantía de mano de obra dentro de los 30 días. El cliente no paga nada.
- **¿Qué cuatro datos usa el FSM para decidir la garantía?**
  Respuesta: La fecha de cierre de la instalación, el serial instalado (que dice qué equipo y de qué fabricante), quién hizo la instalación y el código de causa de la orden nueva.
- **¿Qué significa NFF en un RMA y por qué conviene probar antes de devolver?**
  Respuesta: *No Fault Found*, sin falla encontrada: el fabricante no encuentra la falla y suele cobrar la prueba. Probar en el taller antes de armar el lote evita esos cargos y devuelve al stock equipos que sirven.
- **Fallan 30 ONT por mes en garantía y el viaje completo del RMA dura 60 días. ¿Cuántas ONT hay inmovilizadas en promedio?**
  Respuesta: Unas 60 (30 por mes × 2 meses), por la ley de Little.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué dice la ley de protección al consumidor de tu país sobre la garantía mínima de un equipo, y aplica a un equipo entregado en comodato?
   Pista: busca «garantía legal mínima» junto con el nombre de tu país.
2. ¿Qué son los Incoterms y cuál suele usarse en un envío de RMA al exterior?
   Pista: busca «Incoterms 2020 DAP EXW».
3. ¿Qué es el MTBF de un equipo y cómo lo usa un fabricante para fijar el plazo de garantía?
   Pista: busca «MTBF tiempo medio entre fallas garantía».
4. ¿Cómo se calcula una provisión contable de garantías según las normas NIIF?
   Pista: busca «NIC 37 provisión garantías».
5. ¿Qué es la curva de la bañera en confiabilidad y por qué explica que haya tantas fallas al instalar (DOA)?
   Pista: busca «curva de la bañera mortalidad infantil».

### Para saber más

- [ONT, cap. 12: «La vida de una ONT»](https://aaramirez.github.io/ont/12-ciclo-de-vida-de-la-ont.html) · lectura
- [Documentación de pytest (inglés)](https://docs.pytest.org/en/stable/) · referencia
- [Ley de Little (Wikipedia, inglés)](https://en.wikipedia.org/wiki/Little%27s_law) · lectura
- [OSS, cap. 9: «La fuerza de trabajo en campo»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
