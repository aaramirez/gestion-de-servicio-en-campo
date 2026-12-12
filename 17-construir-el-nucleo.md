---
titulo: "Construir un FSM: modelo de datos, máquina de estados, API y eventos"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 17 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Construir un FSM: modelo de datos, máquina de estados, API y eventos

*Debajo de la consola del despachador y de la app del técnico hay cuatro piezas que deciden si el FSM es confiable: unas tablas bien pensadas, una máquina de estados que no deja cerrar lo que nadie empezó, una API que la expone y unos eventos que nunca se pierden ni se duplican. Este capítulo las construye con Python, FastAPI y SQLite, y compara el resultado con un FSM de código abierto.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html.

Ramiro, el desarrollador líder del servicio de órdenes de Fibra Ejemplo, recibe un pedido de Leonor, la supervisora de campo: «Ayer se cerró una orden que nunca pasó por "en sitio". El técnico dice que estaba en la casa, el sistema dice que no llegó nunca, y el contratista la quiere cobrar». Ramiro abre la base de datos y encuentra lo que temía: la orden tiene un solo campo de estado, que dice `completada`, y nada más. No hay forma de saber por qué estados pasó, quién la movió ni cuándo.

Ese pedido es el punto de partida de este capítulo. Lo que Leonor necesita no es un informe nuevo: es un núcleo de FSM construido de otra manera, donde las reglas de la orden vivan en un solo lugar, cada cambio quede guardado y cada aviso a otro sistema salga una vez y solo una vez. El capítulo arma ese núcleo pieza por pieza. Las secciones con código están marcadas: si no programas, lee el texto y los diagramas, y salta los bloques de código sin perder el hilo.

## Las entidades: de qué está hecha una orden

> **Imagínalo así.** Piensa en la ficha de un paciente en una clínica. Hay una carpeta por paciente, pero adentro no hay una sola hoja: hay una por cada consulta, con el médico que la atendió, lo que encontró, los remedios que recetó y las radiografías. Y en la primera página, una lista con cada vez que el paciente fue internado, dado de alta o derivado, con fecha y firma. Nadie borra una hoja vieja para escribir encima: se agrega una nueva.

El **modelo de datos** (*data model*) es la decisión de qué cosas guarda el sistema y cómo se relacionan. Para un FSM, las cosas que importan son nueve, y todas ya aparecieron en el curso:

- La **orden de trabajo**: qué hay que hacer, dónde, para quién, en qué ventana, con qué prioridad y qué habilidad pide (capítulo [«Tipos de orden»](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html)).
- La **visita**: cada vez que un técnico va a la casa. Una orden puede tener varias, porque el cliente no estaba o faltó material (capítulo [«El ciclo de vida de la orden»](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html)).
- El **técnico**, con su empresa (propia o Cuadrillas del Valle), su zona y su turno; y sus **habilidades**, en una tabla aparte, porque un técnico tiene varias y cada habilidad la tienen varios técnicos.
- La **zona**, que agrupa casas y técnicos (en los datos del curso, `ACA-1` y `ACA-2`).
- La **ventana** de la cita, que suele guardarse como dos campos de la orden: inicio y fin.
- El **material** usado y el **serial** de cada equipo instalado o retirado (capítulo [«El inventario en campo»](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)).
- La **evidencia**: fotos, firma y mediciones, con su huella para probar que no se cambiaron (capítulo [«La app del técnico»](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)).

A esas nueve se suman dos tablas que no se ven en ninguna pantalla y son las que más importan en este capítulo: la **historia de eventos** de cada orden y la **bandeja de salida** de mensajes. Se explican más abajo. La API de la práctica construye justo esas tres: `ordenes`, `eventos` y `bandeja`; las demás están en los archivos de datos del curso (`tecnicos.csv`, `consumos.csv`, `mediciones.csv`) y agregarlas como tablas es el paso siguiente.

*Diagrama: **El modelo de datos del FSM.** En el centro, la orden, con sus datos y su estado actual. Abajo, la visita: una orden tiene muchas. A la derecha, el técnico, que hace las visitas y tiene varias habilidades (una relación de muchos a muchos) y una zona. A la izquierda, lo que deja cada visita: materiales usados, seriales instalados o retirados y evidencias. Arriba, las dos tablas ocultas: la historia de eventos de la orden y su bandeja de salida. El extremo con tres patas de cada línea marca el lado «muchos» de la relación. El diseño de tablas en general está en el curso «Bases de datos».* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-1))

La forma de escribir estas tablas es **SQL** (*Structured Query Language*, lenguaje de consultas estructurado), el idioma de casi todas las bases de datos; el curso [Bases de datos](https://aaramirez.github.io/bases-de-datos/temario.html) lo enseña desde cero. En las prácticas se usa **SQLite**, una base de datos que vive en un solo archivo y viene incluida en Python: no hay servidor que instalar.

Mira cómo se ve una orden real de Las Acacias con todas sus tablas alrededor.

> **Laboratorio interactivo: Esquema vivo**
>
> Elige una orden de Las Acacias y mira qué filas de cada tabla le pertenecen: sus visitas, el técnico y sus habilidades, los materiales, los seriales, las evidencias y su historia de eventos. Prueba con la instalación que necesitó dos visitas y con la de la casa 323, que tiene dos datos fuera de regla.
>
> Toca una tabla del esquema (o usa Tab y Enter) para ver sus filas.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-lab-1

## La máquina de estados en código: transiciones, guardas y efectos

El capítulo 3 dibujó los estados de la orden y quién mueve cada uno. Para el programa, esos dibujos se vuelven una **máquina de estados** (*state machine*): una lista cerrada de estados y, para cada uno, a cuáles se puede pasar. Tiene tres partes:

- Las **transiciones permitidas** (*transitions*): de `en_sitio` se puede pasar a `completada`, `fallida` o `suspendida`, y a nada más. De `asignada` no se puede saltar a `completada`.
- Las **guardas** (*guards*): condiciones extra para que una transición valga. Pasar a `fallida`, `suspendida` o `cancelada` exige un motivo, porque «fallida no es cancelada» y el motivo importa tanto como el estado.
- Los **efectos** (*effects*): lo que cada transición dispara. Completar una orden avisa al CRM, al OSS y al ERP; poner en camino avisa al CRM para el «va en camino» del capítulo anterior.

La regla de oro es que **las reglas viven en un solo lugar**. Si la app del técnico tiene sus propias reglas, la consola del despachador otras y la API otras, tarde o temprano no coinciden, y aparece la orden de Leonor: cerrada desde una pantalla que se saltaba un control. Por eso, en el código de ejemplo del curso, las reglas están en un solo archivo, `api/maquina.py`, y todos los demás lo usan: la API para aceptar o rechazar cada cambio, y el generador de datos para comprobar que cada historia simulada es posible.

*Sección con código.* Así se escriben, en Python, las transiciones y las guardas:

```
ESTADOS = ("creada", "agendada", "asignada", "en_camino", "en_sitio",
           "completada", "fallida", "cancelada", "suspendida")

TRANSICIONES = {
    "creada":     {"agendada", "cancelada"},
    "agendada":   {"agendada", "asignada", "cancelada", "suspendida"},
    "asignada":   {"asignada", "en_camino", "agendada", "cancelada", "suspendida"},
    "en_camino":  {"en_sitio", "asignada", "suspendida"},
    "en_sitio":   {"completada", "fallida", "suspendida"},
    "suspendida": {"agendada", "cancelada"},
    "fallida":    {"agendada", "cancelada"},
    "completada": set(),
    "cancelada":  set(),
}
PIDEN_MOTIVO = {"fallida", "cancelada", "suspendida"}

def verificar(actual, nuevo, motivo=None):
    if nuevo not in TRANSICIONES[actual]:
        raise TransicionProhibida(actual, nuevo)
    if nuevo in PIDEN_MOTIVO and not motivo:
        raise ValueError(f"para pasar a '{nuevo}' hace falta un motivo")
```

Dos detalles merecen una línea. `agendada → agendada` es reprogramar la cita y `asignada → asignada` es reasignar a otro técnico: no cambian de estado, pero son cambios que hay que guardar. Y `completada` y `cancelada` no tienen salida: son **estados finales** (*terminal states*). Si una orden completada resulta mal hecha, no se reabre; se crea otra, de garantía, que apunta a la primera, y así la reincidencia se puede contar.

*Diagrama: **La máquina de estados de la orden, como la ve el programa.** Arriba, el camino de todos los días: creada, agendada, asignada, en camino, en sitio y completada. Los bucles son reprogramar y reasignar; las flechas punteadas hacia atrás, el técnico que no llegó y vuelve a la cola o la orden que se queda sin técnico. Abajo, con borde cálido, los dos desvíos que exigen un motivo: suspendida, a la que se llega desde cuatro estados, y fallida, solo desde en sitio; las dos vuelven a la agenda o terminan en cancelada. Debajo de cada estado, a qué sistema le deja un mensaje en la bandeja de salida.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-2))

## La historia de cada orden: guardar los eventos y no solo el último estado

El problema de Leonor tenía una causa más profunda que una regla mal puesta: la base guardaba **solo el último estado**. Cuando una orden pasaba de `en_sitio` a `completada`, el valor viejo se perdía. Y con él, la respuesta a las preguntas que más importan después: cuánto tiempo estuvo en camino, cuántas veces se reprogramó, quién la reasignó y por qué.

La solución es guardar, además del estado actual, una fila por cada cambio en una tabla de **eventos** (*events*): la orden, el momento, el estado nuevo, quién lo movió y el motivo, si lo hubo. Las filas nunca se borran ni se modifican; solo se agregan. Una tabla así se llama **registro de solo agregar** (*append-only log*), y es la misma idea de la ficha de la clínica.

Así se ve la historia de la luz roja de Carmen en el archivo `datos/eventos.csv` del código del curso, la orden `OT-30165` que atendió Raúl el 21 de octubre:

```
orden,momento,estado,tecnico,motivo
OT-30165,2026-10-21 07:50,creada,,
OT-30165,2026-10-21 08:07,agendada,,
OT-30165,2026-10-21 08:23,asignada,T03,
OT-30165,2026-10-21 10:57,en_camino,T03,
OT-30165,2026-10-21 11:02,en_sitio,T03,
OT-30165,2026-10-21 11:55,completada,T03,
```

De esas seis filas salen casi todos los indicadores del capítulo [«Indicadores»](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html): de creada a completada pasaron cuatro horas; el viaje duró cinco minutos; la reparación, 53. Y la orden de Leonor tendría respuesta en un segundo: si no hay fila `en_sitio`, la orden nunca pasó por ahí, y la máquina de estados no la habría dejado cerrar.

Guardar la historia tiene una ventaja más: el estado actual se puede **reconstruir** recorriendo los eventos en orden. Algunos sistemas llevan esa idea al extremo y no guardan el estado actual en ningún lado, solo los eventos; a ese estilo se le dice **fuente de eventos** (*event sourcing*). El núcleo de este capítulo es más modesto y más común: guarda las dos cosas, el estado actual para consultar rápido y los eventos para saber cómo se llegó ahí, y las escribe juntas, en la misma transacción.

## La API: crear, agendar, asignar, cerrar y consultar

La máquina de estados y las tablas necesitan una puerta para que los demás las usen: la app del técnico, la consola del despachador, el CRM, el OSS. Esa puerta es una **API** (*Application Programming Interface*, interfaz de programación de aplicaciones): un conjunto de direcciones web a las que otro programa manda pedidos y de las que recibe respuestas, casi siempre en **JSON** (*JavaScript Object Notation*), un formato de texto con llaves y comillas que cualquier lenguaje entiende. El diseño de APIs en general está en el curso [Backend y APIs](https://aaramirez.github.io/backend/temario.html); aquí importan cuatro decisiones propias de un FSM.

**Una dirección por intención, no por campo.** En lugar de dejar que cualquiera cambie el campo `estado` de una orden, la API ofrece acciones con nombre: crear, agendar, asignar, cambiar de estado, cerrar. Cada acción pasa por la máquina de estados.

**Errores que se entienden.** Cuando alguien intenta cerrar una orden que nunca pasó por `en_sitio`, la API no contesta «error 500»: contesta un código **409** (*Conflict*, conflicto), que en **HTTP** (*Hypertext Transfer Protocol*, protocolo de transferencia de hipertexto) quiere decir «tu pedido choca con el estado actual», y un mensaje que dice desde qué estado se puede ir a dónde. Si lo que falta es un dato, como el motivo de una fallida, contesta **422** (*Unprocessable Content*, contenido que no se puede procesar). La app del técnico muestra esos mensajes tal cual.

**El cierre trae todo junto.** Cerrar una instalación no es solo cambiar el estado: trae el serial instalado, la potencia, el código de cierre y las evidencias. La API valida todo eso antes de aceptar (sin serial no se cierra una instalación, como en el capítulo [«Cierre y códigos»](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html)) y lo guarda en la misma transacción que el cambio de estado.

**Consultar es barato; cambiar es cuidadoso.** Las consultas (la orden, su historia, las órdenes del día de un técnico) no cambian nada y se pueden repetir sin miedo. Los cambios pasan por la máquina, la historia y la bandeja de salida.

### Práctica (en la terminal): Levanta la API de órdenes y prueba las transiciones prohibidas

Vas a correr la API del código de ejemplo del curso, hecha con **FastAPI** (una biblioteca de Python para escribir APIs) y SQLite, recorrer una orden de punta a punta con un programa que le habla a la API y mirar qué contesta cuando alguien intenta saltarse un estado. Necesitas Python 3.11 o más nuevo y dos terminales. Si ya descargaste el código en un capítulo anterior, entra a la carpeta `fsm-ejemplo`, activa el entorno y salta a la línea de `uvicorn`.

```
# Windows (PowerShell)
curl.exe -L -o fsm-ejemplo.zip https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip
tar -xf fsm-ejemplo.zip
cd fsm-ejemplo
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn api.app:app --port 8000
# en la segunda terminal, dentro de fsm-ejemplo:
.venv\Scripts\Activate.ps1
python -m cap17.demo
python -m pytest cap17 -q

# macOS y Linux
curl -L -o fsm-ejemplo.zip https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip
unzip fsm-ejemplo.zip
cd fsm-ejemplo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn api.app:app --port 8000
# en la segunda terminal, dentro de fsm-ejemplo:
source .venv/bin/activate
python -m cap17.demo
python -m pytest cap17 -q
```

1. La primera terminal queda ocupada con la API. Abre `http://127.0.0.1:8000/docs` en el navegador: es la documentación que FastAPI arma sola, con un botón para probar cada dirección.
2. En la segunda terminal, `cap17.demo` crea una instalación en la casa 301 con una clave de idempotencia, la agenda, la asigna a Marta (`T02`) e intenta cerrarla sin que haya salido. Lee la respuesta de cada paso: el código HTTP y el JSON.
3. Mira los dos rechazos del medio y la historia que se imprime al final, con un renglón por cambio. Después mira la bandeja de salida: los mensajes para el CRM, el OSS y el ERP.
4. Desde `/docs`, abre `POST /ordenes`, crea una orden con el encabezado `Idempotency-Key` y mándala dos veces con la misma clave.
5. `pytest` corre las pruebas automáticas de la API; lee sus nombres en `cap17/test_api.py`. Al terminar, detén la API con Ctrl+C. La base queda en el archivo `fsm.db`, que puedes borrar.

**Qué observar:** cerrar una orden que nunca pasó por «en sitio» devuelve `409` con el error `transicion_prohibida`, un mensaje que dice desde qué estado se puede ir a dónde y la lista `permitidas`; la orden queda igual, en `asignada` y versión 3. Cerrar sin el serial devuelve `422` (`dato_faltante`), otra regla: la del cierre del capítulo 2. La historia guarda cada cambio con su estado anterior, y cada respuesta trae la `version`, que sube en uno por cambio. La bandeja tiene cinco mensajes: uno al agendar, uno al salir y tres al completar. Y la segunda creación con la misma clave contesta `200` en lugar de `201`, con `"repetida": true` y el mismo número de orden (las de la API empiezan en `OT-50001`): ninguna orden nueva.

## Publicar eventos: la cola de mensajes y la bandeja de salida

Cada cambio de estado tiene efectos fuera del FSM: el CRM avisa al cliente, el OSS activa el servicio, el ERP descuenta el material. Esos avisos viajan por una **cola de mensajes** (*message queue*) o un bus de eventos, que los guarda hasta que el destinatario los lee. El capítulo anterior mostró qué viaja; aquí importa cómo salen sin perderse.

El problema es sutil. Guardar el cambio en la base y publicar el aviso en la cola son dos operaciones en dos sistemas distintos, y no hay forma de hacerlas «a la vez». Si el FSM guarda y después publica, y el proceso se cae entre las dos, la orden queda completada y nadie se entera: el OSS no activa, el cliente no navega. Si publica y después guarda, y se cae entre las dos, el OSS activa un servicio de una orden que el FSM no tiene como completada. Y si la cola está caída justo en ese momento, el aviso se pierde igual.

La solución es el patrón de la **bandeja de salida** (*transactional outbox*). En la misma transacción en que se guardan el estado nuevo y el evento de la historia, se guarda una fila más en la tabla `bandeja`: «hay que avisarle al CRM que la orden `OT-30165` se completó». Las tres escrituras quedan juntas o no queda ninguna, porque las tres van a la misma base. Después, un proceso aparte, el **repartidor** o publicador (*relay*), lee la bandeja, publica en la cola lo que esté pendiente y lo marca como enviado. Si la cola está caída, el repartidor espera y reintenta; si el repartidor se cae a la mitad, al volver publica otra vez lo que no alcanzó a marcar.

El resultado es una garantía con un costo conocido: **cada aviso sale al menos una vez, nunca cero**, y a veces sale dos. De ese «a veces dos» se encarga la sección siguiente. El curso [Arquitectura de los sistemas de un telco, cap. 10](https://aaramirez.github.io/arquitectura-de-sistemas-telco/10-orquestacion-y-sagas.html) explica el patrón desde el mapa del operador; aquí está por dentro del FSM.

*Diagrama: **Un cierre con bandeja de salida, mensaje por mensaje.** Cinco participantes: la app del técnico, la API del FSM, la base SQLite, el repartidor y la cola de mensajes con el CRM detrás. En «pedir» (①), la app manda el cierre a `/ordenes/OT-…/transiciones`. En «guardar» (② a ④), dentro de una sola transacción, la API verifica la transición, actualiza la orden y su versión, agrega el evento a la historia y deja tres mensajes en la bandeja: para el CRM, el OSS y el ERP; si la transición está prohibida, contesta 409 y no guarda nada. En «responder» (⑤), la app recibe la confirmación: el técnico puede seguir. En «repartir» (⑥ a ⑧), el repartidor lee los pendientes, los publica y los marca como publicados. La línea punteada separa lo que el técnico espera de lo que pasa después, sin él.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-3))

Pruébalo cortando la cola a mitad de un día de cierres.

> **Laboratorio interactivo: Eventos perdidos**
>
> Jorge cierra seis órdenes seguidas. Mueve el momento en que se cae la cola de mensajes y cuánto tarda en volver, y elige si el FSM se reinicia justo después de guardar una orden. Compara qué recibe el CRM con la bandeja de salida y sin ella: avisos perdidos, avisos repetidos y clientes que nunca supieron que su orden se cerró.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-lab-2

## Idempotencia: la misma orden enviada dos veces es una sola orden

Del otro lado pasa lo mismo, al revés. El ticket de la luz roja de Carmen le pide una visita al FSM. El FSM la crea y contesta, pero la respuesta se pierde en la red. El sistema de tickets no sabe si la orden se creó, espera unos segundos y **reintenta**. Si el FSM crea otra orden, Carmen tendrá dos visitas, Raúl irá dos veces o, peor, dos técnicos tocarán el mismo timbre.

La protección se llama **idempotencia** (*idempotency*): una operación es idempotente si hacerla dos veces deja todo igual que hacerla una. Para crear órdenes se logra con una **clave de idempotencia** (*idempotency key*): el que pide manda un identificador único de *esa intención*, y el FSM lo guarda junto con la orden que creó. Si llega otro pedido con la misma clave, el FSM no crea nada: devuelve la misma orden y la misma respuesta que la primera vez.

¿Qué sirve como clave? El identificador que ya numeró el dueño del pedido, el mismo del capítulo anterior: el número del ticket para una reparación, el de la orden de servicio y su paso para una instalación (`OS-77120`). En la API de la práctica viaja en el encabezado HTTP `Idempotency-Key`, el nombre que usan muchas APIs públicas. Dos detalles hacen la diferencia:

- **La clave se protege también en la base.** La API busca la clave antes de crear, pero si dos pedidos iguales llegan en el mismo milisegundo, los dos pueden no encontrarla. Por eso la columna `clave_idempotencia` tiene una **restricción de unicidad** (*UNIQUE*): la base rechaza la segunda inserción aunque el programa se haya equivocado.
- **La misma clave con datos distintos no es una repetición.** Si el ticket reintenta con la misma clave pero otra dirección, algo está mal del otro lado. La API del curso devuelve la primera orden sin mirar; una versión más estricta compararía los datos y contestaría con un error en lugar de adivinar cuál vale.

Lo mismo vale para los cambios de estado que manda la app del técnico, que reintenta cada vez que la señal va y viene, y para los avisos que recibe el CRM desde la bandeja de salida: cada mensaje lleva un identificador fijo y el que lo recibe recuerda los que ya procesó. El curso [Gestores de OLT, cap. 10](https://aaramirez.github.io/gestores-de-olt/10-tareas-idempotentes.html) muestra la otra forma de lograrla, la de pedir el estado final en lugar de la acción, aplicada a la OLT.

*Diagrama: **El ticket reintenta y el FSM crea una sola orden.** Tres participantes: el sistema de tickets, la API del FSM y su base. En «primer intento» (① a ③), el ticket pide la visita con su clave, la base guarda la orden junto con la clave y la API responde 201, pero la respuesta se pierde (la cruz). En «reintento» (④ a ⑥), el ticket repite el pedido con la misma clave; la API la encuentra en la base y devuelve la misma orden, con 200 y la marca «repetida». Abajo, la red de seguridad: si dos pedidos llegan a la vez, la restricción de unicidad de la base rechaza al segundo.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-4))

## Construir o comprar

Con las piezas a la vista, la pregunta de Fernando, el gerente de tecnología, es la de siempre: ¿esto se construye o se compra? El mercado tiene plataformas maduras. Entre las comerciales, como ejemplos públicos, **Salesforce Field Service**, **ServiceNow Field Service Management**, **Dynamics 365 Field Service** y **Oracle Field Service**. Entre las abiertas, **Odoo**, con su módulo de servicio en campo y los módulos comunitarios de la **OCA** (*Odoo Community Association*, asociación de la comunidad de Odoo), y **ERPNext**, con sus visitas de mantenimiento.

Todas traen las piezas de este capítulo: órdenes con estados, técnicos con habilidades y zonas, agenda y, las comerciales, despacho con mapa, optimización de rutas (a veces como módulo aparte) y app móvil sin conexión. Lo que ninguna trae es lo que Fibra Ejemplo sabe de su propia red:

- La integración con su OSS, su gestor de OLT y su ACS, con sus identificadores.
- La validación de la serie contra lo que ve la OLT y el umbral de aceptación de −24 dBm en la roseta.
- El catálogo de códigos de cierre y de causa, las reglas de garantía y el baremo de Cuadrillas del Valle.
- Las definiciones de los indicadores: qué ventana, qué criterio y qué exclusiones tiene la reincidencia.

Por eso la pregunta real no es «construir o comprar», sino **qué se compra y qué se construye siempre**. Comprar una plataforma ahorra años en las piezas genéricas; las reglas y las conexiones siguen siendo trabajo propio, y conviene escribirlas con el mismo cuidado de este capítulo: en un solo lugar, con historia y con eventos que no se pierden.

*Diagrama: **Construir o comprar, pieza por pieza.** Una fila por pieza del FSM y tres columnas: las plataformas comerciales, las abiertas y lo que el operador construye o configura siempre. Las cinco primeras filas (órdenes, técnicos, despacho, rutas y app sin conexión) las traen las plataformas, enteras o en parte. Las cinco de abajo (integraciones con la red, validación de la serie y la potencia, catálogo de códigos, reglas de garantía y baremo, e indicadores propios) están solo en la columna de lo propio: ningún producto sabe cómo es la red de Fibra Ejemplo.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-6))

La mejor forma de entender qué trae una plataforma es leer su modelo de datos, y una abierta permite hacerlo sin instalar nada.

### Práctica (en el navegador): Lee el modelo de datos del FSM abierto de la OCA

Vas a leer en GitHub, sin instalar nada, el módulo `fieldservice` de la OCA, la base de los módulos comunitarios de servicio en campo de Odoo, y compararlo con las tablas de este capítulo. Los archivos son Python: no hace falta entenderlo todo, alcanza con buscar los nombres que se indican (Ctrl+F en el navegador). Usa la rama 17.0, la misma que cita el `README.md` del código del curso.

1. Abre la carpeta de modelos: [github.com/OCA/field-service/tree/17.0/fieldservice/models](https://github.com/OCA/field-service/tree/17.0/fieldservice/models). Cada archivo `fsm_*.py` es una tabla.
2. Abre `fsm_order.py`, la orden. Busca `_name = "fsm.order"` y, debajo, los campos: `stage_id` (la etapa), `person_id` (el técnico asignado), `location_id` (el lugar), `request_early` y `request_late` (la ventana que pidió el cliente), `scheduled_date_start` y, por otro lado, `date_start` y `date_end` (lo agendado y lo real). Busca también `_inherit = ["mail.thread", ...]` y la palabra `tracking`.
3. En el mismo archivo, busca `def write` y `def action_complete`, y lee qué hacen con la etapa «completada».
4. Abre `fsm_stage.py` y el archivo de datos [fsm_stage.xml](https://github.com/OCA/field-service/blob/17.0/fieldservice/data/fsm_stage.xml): ¿qué etapas trae el módulo y cuáles tienen `is_closed`?
5. Abre `fsm_location.py` y `fsm_person.py`: busca `fsm_parent_id` en el lugar y `category_ids` y `territory_ids` en el técnico.
6. Vuelve a la [raíz del repositorio](https://github.com/OCA/field-service/tree/17.0) y mira los nombres de los otros módulos: `fieldservice_skill`, `fieldservice_stock`, `fieldservice_route`, `fieldservice_stage_validation`.

**Qué observar:** la orden, el lugar, el técnico y las etapas ya están resueltos, y en algunas cosas mejor que en el ejemplo del curso: los lugares se anidan (`fsm_parent_id`, un edificio con sus departamentos) y el técnico tiene zonas (`territory_ids`). Las etapas, en cambio, son una lista libre ordenada por `sequence`, y el módulo trae solo tres: *New*, *Completed* y *Cancelled*, las dos últimas con `is_closed`. No hay una tabla de transiciones permitidas: la única guarda es que «completada» no se puede elegir arrastrando la tarjeta en el tablero, solo con el botón que llama a `action_complete` (el `write` lo revisa con el campo `is_button`). Una orden puede pasar de cualquier etapa a cualquier otra; para algo como el 409 de este capítulo habría que agregar código, y `fieldservice_stage_validation` solo exige que ciertos campos estén llenos en cada etapa. La historia existe, pero de otra forma: `mail.thread` con `tracking=True` deja un mensaje por cada cambio de etapa en el historial de la orden, pensado para que lo lean personas, no como una tabla de eventos para calcular indicadores. Y no hay bandeja de salida ni clave de idempotencia: las integraciones con el CRM, el OSS o la OLT son trabajo propio, como dice la última columna de la figura. Las habilidades, el stock y las rutas vienen en módulos aparte.

> **Un caso real.** Un operador FTTH de la región compró una plataforma de servicio en campo reconocida y la puso en marcha en pocos meses. Al año, el equipo de sistemas mantenía una capa de integraciones más grande que la plataforma misma: cada sistema vecino tenía su conector, cada conector su copia de las reglas de la orden, y los cierres que fallaban a mitad de camino se arreglaban a mano cada mañana. El cambio que más ayudó no fue técnico al principio: fue decidir que las reglas de la orden vivían solo en la plataforma y que todo lo demás publicaba y escuchaba eventos con un identificador común, con una bandeja de salida en cada conector. La lección: comprar la plataforma resolvió las pantallas; el núcleo confiable hubo que construirlo igual.

> **En la práctica.** Si supervisas campo y te cuesta probar qué pasó con una orden, pide ver su historia de eventos, no solo su estado: si el sistema no la guarda, ese es el primer pedido de mejora. Si despachas y una orden «no se deja cerrar», el mensaje de error dice desde qué estado se puede ir a dónde: casi siempre falta marcar en camino o en sitio. Si trabajas en sistemas y vas a conectar algo al FSM, pregunta tres cosas antes de escribir código: qué clave de idempotencia vas a mandar, cómo te enteras de los cambios (eventos, no consultas cada cinco minutos) y qué pasa con tus avisos si tu proceso se cae a la mitad.

Lo que te llevas: **la orden es una máquina de estados con historia: las reglas viven en un solo lugar y cada cambio sale como evento.** Las tablas guardan lo que pasó y no solo cómo quedó, la API no deja hacer lo que la máquina prohíbe, la bandeja de salida garantiza que ningún aviso se pierda y la idempotencia, que ninguno se duplique.

### Pruébate

- **¿Por qué no alcanza con guardar el estado actual de una orden?**
  Respuesta: Porque se pierde cómo se llegó a él: cuánto estuvo en cada estado, cuántas veces se reprogramó, quién la movió y por qué. La historia de eventos responde esas preguntas y permite calcular los indicadores.
- **¿Qué diferencia hay entre una transición, una guarda y un efecto?**
  Respuesta: La transición dice a qué estados se puede pasar desde uno dado; la guarda es una condición extra para que valga, como exigir un motivo para fallida; el efecto es lo que dispara, como el aviso al CRM al completar.
- **¿Qué responde la API si alguien intenta pasar una orden de asignada a completada?**
  Respuesta: Un 409 (conflicto) con un mensaje que dice que desde asignada solo se puede ir a asignada, en camino, agendada, cancelada o suspendida. No guarda nada.
- **¿Qué problema resuelve la bandeja de salida y qué costo tiene?**
  Respuesta: Resuelve que un aviso se pierda si el proceso se cae entre guardar el cambio y publicarlo, o si la cola está caída. El costo es que un aviso puede salir dos veces, y por eso el que lo recibe tiene que reconocer los repetidos.
- **El ticket reintenta un pedido de visita con la misma clave pero con otra dirección. ¿Qué debería hacer el FSM?**
  Respuesta: Rechazarlo con un error: la misma clave con datos distintos no es una repetición, es una inconsistencia del otro lado.
- **¿Por qué una orden completada no se reabre si el trabajo quedó mal?**
  Respuesta: Porque completada es un estado final: se crea una orden nueva, de garantía, que apunta a la primera. Así se conserva la historia y la reincidencia se puede contar.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué significan las letras de ACID en una base de datos y cuál de ellas es la que hace funcionar la bandeja de salida?
   Pista: busca «propiedades ACID transacciones».
2. ¿Qué es la captura de cambios de datos (CDC) y cómo puede reemplazar al repartidor de la bandeja de salida?
   Pista: busca «change data capture outbox Debezium».
3. ¿Qué diferencia hay entre los métodos HTTP PUT, PATCH y POST respecto de la idempotencia?
   Pista: busca «métodos HTTP idempotentes [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)».
4. ¿Qué es el control de concurrencia optimista y cómo evita que dos personas cambien la misma orden a la vez sin darse cuenta?
   Pista: busca «optimistic locking version column».
5. ¿Qué licencia tienen los módulos de la OCA y qué obliga a hacer si se modifican y se ofrecen como servicio?
   Pista: busca «licencia AGPL-3.0».

### Para saber más

- [El patrón de bandeja de salida transaccional (microservices.io, inglés)](https://microservices.io/patterns/data/transactional-outbox.html) · referencia
- [Documentación de FastAPI (inglés)](https://fastapi.tiangolo.com/) · referencia
- [Módulos de servicio en campo de la OCA en GitHub (inglés)](https://github.com/OCA/field-service) · código
- [Orquestación y sagas, capítulo 10 de Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/10-orquestacion-y-sagas.html) · lectura
- [Tareas idempotentes, capítulo 10 de Gestores de OLT](https://aaramirez.github.io/gestores-de-olt/10-tareas-idempotentes.html) · lectura
