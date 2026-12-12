---
titulo: "Indicadores: SLA, primera visita, productividad y costo por orden"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 15 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Indicadores: SLA, primera visita, productividad y costo por orden

*Un FSM guarda la hora de cada cambio de estado de cada orden. Con eso se calculan los pocos números que dicen si el servicio en campo funciona: cuánto se tarda contra lo prometido, si se llega a la hora, si se resuelve a la primera, cuánto rinde cada técnico, cuánto cuesta cada orden y cuánto trabajo espera. Este capítulo los define uno por uno y enseña a leerlos de a pares, porque cada uno miente si se mira solo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html.

Fernando, el gerente de tecnología de Fibra Ejemplo, tiene diez minutos en la reunión mensual para contar cómo le fue al trabajo de campo. Leonor le preparó un tablero con cuarenta números. Fernando lo mira y le pregunta lo único que le importa: «¿Estamos mejor o peor que el mes pasado, y dónde?».

Leonor no puede contestar con cuarenta números. Tiene que elegir unos pocos que digan lo esencial, que se calculen siempre igual y que no se puedan mejorar a costa de empeorar otra cosa sin que se note. Este capítulo trata de esa elección: qué indicadores tiene un servicio en campo, de qué datos del **FSM** (*Field Service Management*, gestión del servicio en campo), el sistema que organiza el trabajo de los técnicos, sale cada uno, qué trampas tiene cada cálculo y por qué se leen siempre de a pares.

> **Imagínalo así.** El tablero de un auto no muestra cien luces. Muestra la velocidad, el combustible, la temperatura del motor y, si algo anda mal, una luz que se enciende. Con eso el conductor decide. Y ningún número se lee solo: ir rápido está bien si el motor no se recalienta; gastar poco combustible está bien si llegas a tiempo. Un tablero de campo es igual: pocos indicadores, cada uno con su contrapeso, y una luz cuando algo se sale de lo normal.

## De dónde salen los números: la historia de cada orden

Todos los indicadores de este capítulo salen de dos tablas del FSM. La de **órdenes de trabajo** (*work orders*) dice qué es cada una: tipo, casa, técnico, ventana de cita, prioridad, código de cierre y de causa. La de **eventos** (*events*) guarda cada cambio de estado con su hora exacta: creada, agendada, asignada, en camino, en sitio, completada, fallida o cancelada, como los define el [capítulo 3](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html).

Un **indicador clave** (*key performance indicator*, **KPI**) es casi siempre una resta entre dos de esas horas o una proporción entre dos conteos de órdenes. Cuánto tardó una reparación es la hora de «completada» menos la de «creada». Si se llegó a la hora es comparar la hora de «en sitio» con la ventana. Por eso un FSM que guarda solo el último estado, y no la historia, no puede calcular casi ningún indicador: la historia de eventos del [capítulo 17](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html) no es un lujo técnico sino la materia prima del tablero.

*Diagrama: **Los relojes de una orden de reparación.** Una línea de tiempo horizontal con los eventos de una reparación de Las Acacias: creada el lunes a las 9:10, agendada a las 9:25 con ventana de 14:00 a 17:00, asignada, en camino a las 14:20, en sitio a las 14:45 y completada a las 15:40. Debajo, cinco barras que miden tramos distintos de la misma historia: el tiempo de reparación contra el SLA (de creada a completada, 6 h 30 min), el cumplimiento de cita (si «en sitio» cae dentro de la ventana), el tiempo en sitio (55 min), el traslado (25 min) y la espera del cliente hasta la cita. A la derecha, el indicador al que alimenta cada barra.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-1))

## Tiempos: de la venta a la instalación y del reclamo a la reparación, contra el SLA comprometido

Los dos tiempos que más importan al cliente son cuánto tarda en tener el servicio después de comprarlo y cuánto tarda en recuperarlo después de reclamar.

**Tiempo de instalación** (*time to install*). Desde que se crea la orden de instalación (cuando el pedido comercial ya pasó la factibilidad y el **OSS** (*Operations Support Systems*, sistemas de soporte de la operación) generó la tarea de campo) hasta que la instalación se completa. Hay quien lo mide desde la venta: es más honesto con el cliente, pero mezcla demoras que no son de campo, como la factibilidad o la aprobación de crédito.

**Tiempo de reparación** (*time to repair*, **TTR**). Desde que se crea la orden de reparación hasta que se completa como resuelta. Antes de llegar al FSM, el reclamo pasó por el **CRM** (*Customer Relationship Management*, gestión de la relación con el cliente) o por el **NMS** (*Network Management System*, sistema de gestión de red).

Cada uno se compara con un **SLA** (*Service Level Agreement*, acuerdo de nivel de servicio), el plazo comprometido: por ejemplo, instalar en 5 días hábiles y reparar en 24 horas para residenciales, y en 8 o 4 horas para clientes empresa como la Farmacia Las Acacias o el Colegio Los Álamos. El SLA de disponibilidad del servicio de red, con sus porcentajes de minutos caídos al mes, es otro acuerdo y vive en el OSS (lo explica el curso [OSS](https://aaramirez.github.io/oss/10-gestion-de-servicio.html)); aquí se trata el plazo de la visita.

El indicador que se publica no es el promedio, sino el **cumplimiento del SLA**: qué porcentaje de las órdenes se completó dentro del plazo. Un promedio de 20 horas puede esconder que la mitad de las reparaciones tardó 4 horas y la otra mitad, 36: el cliente que esperó 36 no se consuela con el promedio.

### Horas hábiles u horas corridas

Hay una decisión que cambia todos los tiempos: si el reloj corre todo el día, todos los días (**horas corridas**, *calendar hours*), o solo en el horario de trabajo (**horas hábiles**, *business hours*). Una reparación reclamada el viernes a las 17:00 y resuelta el lunes a las 10:00 tardó 65 horas corridas. Si el horario de campo es de lunes a sábado, de 8:00 a 18:00, tardó 1 hora del viernes, 10 del sábado y 2 del lunes: 13 horas hábiles.

Ninguna de las dos es la correcta: depende de lo que se prometió. Si el contrato dice «24 horas» y el cliente entiende un día de reloj, medir en horas hábiles hace que el tablero diga «cumplido» mientras el cliente lleva tres días sin Internet. Si el operador no trabaja los domingos y lo dice, medir en corridas castiga a los técnicos por un horario que no eligieron. Lo importante es **escribir cuál se usa, con qué calendario y qué feriados**, y no mezclar: un SLA en horas hábiles se mide en horas hábiles.

*Diagrama: **La misma reparación en dos relojes.** Una semana dibujada como una franja de días, de viernes a lunes, con el horario de campo (lunes a sábado, de 8:00 a 18:00) sombreado. La reparación se crea el viernes a las 17:00 y se completa el lunes a las 10:00. Arriba, el reloj de horas corridas avanza sin parar: 65 horas. Abajo, el reloj de horas hábiles solo avanza en lo sombreado: 1 hora el viernes, 10 el sábado, 0 el domingo y 2 el lunes, 13 horas. A la derecha, el SLA de 24 horas: con el reloj corrido está incumplido; con el hábil, cumplido.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-2))

### Práctica (en la terminal): Calcula los indicadores de noviembre en horas hábiles y corridas

Con el código de ejemplo del curso vas a calcular los indicadores de noviembre en Las Acacias a partir de las órdenes y su historia de eventos, con los dos relojes, y a guardar un tablero simple como página web. Necesitas Python 3.11 o más nuevo y el proyecto `fsm-ejemplo` instalado como dice su `README.md`. Los comandos van desde la carpeta `fsm-ejemplo`, con el entorno virtual activado.

```
python -m cap15.indicadores
python -m cap15.indicadores --html tablero.html
```

El script toma las órdenes completadas en noviembre, busca en `eventos.csv` la hora de «en camino», «en sitio» y «completada» de cada una y calcula los tiempos con los dos relojes: horas corridas y horas hábiles de lunes a sábado, de 8:00 a 18:00. El SLA es el mismo número en los dos: 120 horas para instalar y 24 para reparar. Las horas hábiles se cuentan día por día:

```
def horas_habiles(a, b):
    total, dia = 0.0, a.date()
    while dia <= b.date():
        if dia.weekday() < 6:                      # lunes a sábado
            s = max(a, datetime.combine(dia, time(8)))
            e = min(b, datetime.combine(dia, time(18)))
            if e > s:
                total += (e - s).total_seconds() / 3600
        dia += timedelta(days=1)
    return total
```

1. Mira la tabla de tiempos: para instalación y reparación, la mediana y el porcentaje dentro del SLA con cada reloj.
2. Lee los indicadores del mes: cumplimiento de cita, primera visita, visitas fallidas y costo medio.
3. Compara la productividad por técnico (órdenes por día y porcentaje de tiempo productivo) y el backlog al final de cada semana.
4. Abre `tablero.html` en el navegador y compara las dos zonas.

**Qué observar:** el indicador que más cambia es el SLA de reparación: 61,9 % dentro de las 24 horas corridas y 97,7 % dentro de las 24 horas hábiles, sobre las mismas 176 reparaciones; el de instalación va del 74,7 al 100 %. El mismo trabajo «cumple» o «no cumple» según el reloj que diga el contrato. El cumplimiento de cita es del 92,8 % y la resolución en la primera visita, del 93,0 %. En el tablero por zona aparece el contrapeso: `ACA-2` tiene la reincidencia a 30 días más alta (34,1 % contra 4,9 % en `ACA-1`) y también el peor SLA de reparación en horas corridas (58,9 % contra 67,2 %): ahí vuelven las casas de la caja con humedad y de los conectores sucios. Los costos son de ejemplo, inventados para el curso.

## Cumplimiento de cita: llegar dentro de la ventana

El **cumplimiento de cita** (*on-time arrival*, llegada a tiempo) es el porcentaje de visitas en las que el técnico llegó dentro de la ventana prometida al cliente. Se calcula con la hora del evento «en sitio», que la app del [capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html) registra con la ubicación del teléfono, y la ventana de la orden: si la ventana era de 14:00 a 17:00 y el técnico marcó «en sitio» a las 14:45, cumplió.

Tres decisiones cambian el número:

- **Qué ventana**: la que se le prometió al cliente al agendar o la última reprogramada. Si el operador reprogramó la cita del cliente por su cuenta y después llegó a tiempo a la nueva, ¿cumplió? Lo honesto es medir las dos: puntualidad sobre la cita vigente y porcentaje de citas reprogramadas por el operador.
- **Qué pasa con las visitas fallidas**: si el técnico no llegó nunca, la cita está incumplida, aunque no haya evento «en sitio». Un cálculo que solo mira las órdenes con «en sitio» se olvida justamente de las peores.
- **Tolerancia**: algunos operadores aceptan unos minutos de gracia. Si se usa, se escribe.

El cumplimiento de cita depende más del despacho y de las rutas (capítulos [5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html) y [6](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html)) que de la velocidad del técnico: una ruta mal armada hace llegar tarde a cualquiera. Por eso se corta por despachador y por zona, no solo por técnico.

## Resolución en la primera visita y su relación con la reincidencia

La **resolución en la primera visita** (*first-time fix rate*, **FTF**) es el porcentaje de órdenes que se resolvieron en la primera visita, sin necesidad de volver. En las instalaciones se le dice también **instalación al primer intento** (*first-time right*, **FTR**), como en el capítulo de fuerza de campo del curso OSS. Lo bajan las visitas que terminan en «cliente ausente», «falta material», «hace falta otra cuadrilla» o «pendiente».

Su pariente cercano es la reincidencia del [capítulo 13](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html), y conviene no confundirlos:

- La **primera visita** mira **dentro** de la orden: ¿se resolvió en la primera ida, o la misma orden necesitó dos visitas?
- La **reincidencia** mira **después** de la orden: la orden se cerró como resuelta, pero a los pocos días hizo falta otra.

Juntos cuentan la historia completa. Un FTF alto con reincidencia alta es el peor caso escondido: el técnico cierra todo a la primera, pero cierra cosas que no quedaron bien. Un FTF bajo con reincidencia baja es un técnico prolijo al que le falta material o al que le dan órdenes que no se pueden resolver en una visita. Por eso una medida que combina las dos es útil: **resuelto y sostenido**, el porcentaje de órdenes resueltas en la primera visita que además no reincidieron en la ventana.

## Productividad: órdenes por técnico y por día, tiempo productivo frente a traslados

La **productividad** (*productivity*) más simple es **órdenes completadas por técnico por día**. Es fácil de entender y fácil de engañar: una instalación de dos horas y un retiro de veinte minutos cuentan igual. Por eso se usa una versión ponderada: cada tipo de orden vale su duración estándar (por ejemplo, una instalación vale 1,0, una reparación 0,6 y un retiro 0,3), y la productividad es la suma de puntos por técnico por día.

La otra mirada es cómo se reparte la jornada. Con los eventos se puede separar:

- **Tiempo en sitio** (*wrench time*, tiempo de herramienta): de «en sitio» a «completada». Es el tiempo en que se trabaja para el cliente.
- **Traslado** (*travel time*): de «en camino» a «en sitio».
- **El resto**: carga de la camioneta, almuerzo, esperas, trámites.

La **utilización** (*utilization*) es el tiempo en sitio dividido por el tiempo de turno. En el trabajo de campo, una utilización del 50 al 60 % es normal: la calle obliga a manejar. Si un técnico tiene 30 %, mira sus rutas antes que a él; si tiene 85 %, mira si está saltándose pasos.

## Costo por orden: mano de obra, traslado, materiales y visitas fallidas

El **costo por orden** (*cost per work order*) suma lo que cuesta completar una orden y lo divide entre las órdenes completadas. Tiene cuatro componentes:

- **Mano de obra**: las horas del técnico propio por su costo por hora, o el baremo del contratista del [capítulo 14](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html).
- **Traslado**: los kilómetros de la camioneta, el combustible y el tiempo de manejo.
- **Materiales**: el cable, los conectores, la roseta; el equipo con serial se cuenta aparte, porque es un activo que vuelve (capítulo [9](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)).
- **Visitas fallidas y repetidas**: cada visita que no resolvió y cada reincidencia es mano de obra y traslado que se gastó sin completar nada. Este componente se esconde si se divide solo entre las órdenes completadas y no se muestra aparte.

El cuarto componente es el que conecta el costo con la calidad: una reincidencia del 10 % no solo molesta al cliente, sino que encarece en un 10 % cada reparación. Los costos de cada concepto (sueldos, combustible, materiales, pagos a contratistas) viven en el **ERP** (*Enterprise Resource Planning*, planificación de recursos de la empresa), a fondo en [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html); el FSM pone las cantidades: horas, kilómetros, materiales y visitas.

*Diagrama: **De qué está hecho el costo de una orden.** Tres barras apiladas horizontales, una por tipo de orden (instalación, reparación y retiro), cada una dividida en mano de obra, traslado, materiales y visitas fallidas o repetidas. La instalación es la barra más larga y la de más materiales; en la reparación pesa más la parte de visitas fallidas y repetidas; en el retiro, el traslado es casi la mitad. A la derecha, el costo total de cada una con valores de ejemplo y, debajo, qué pasa con la barra de reparación si la reincidencia baja del 12 al 6 %.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-3))

## Backlog: las órdenes que esperan, su edad y su tendencia

El **backlog** (cartera pendiente, *backlog*) son las órdenes abiertas que todavía no se completaron: creadas, agendadas o asignadas, pero no cerradas. Es el indicador que avisa antes que los demás, porque los tiempos y el SLA solo se calculan cuando la orden se cierra, mientras que el backlog crece hoy.

Se mira de tres maneras:

- **El tamaño**: cuántas órdenes hay abiertas, por tipo y por zona.
- **La edad** (*aging*): cuánto lleva abierta cada una, en tramos (menos de un día, de 1 a 3, de 3 a 5, más de 5). Las órdenes más viejas que el SLA ya están incumplidas, aunque todavía no se hayan cerrado.
- **La tendencia**: si cada día entran más órdenes de las que se completan, el backlog crece; si entran menos, se achica.

La cuenta es la de una bañera. Cada día, el backlog de mañana es el de hoy más las órdenes que entran menos las que se completan. Si la demanda es de 30 órdenes por día y la capacidad de 28, el backlog crece dos órdenes por día, y con él la espera de cada cliente nuevo. Lo engañoso es que el desfase es pequeño todos los días y enorme al cabo de un mes: dos órdenes por día son sesenta órdenes, más de dos días de trabajo de todo el equipo, acumulados en la cola.

*Diagrama: **El backlog es una bañera.** A la izquierda, una canilla que abre la demanda diaria (órdenes nuevas que entran); a la derecha, un desagüe que es la capacidad (órdenes que se completan). El agua en la bañera es el backlog, dividida en franjas de edad: abajo, las órdenes más viejas (más de 5 días, ya fuera del SLA de instalación); arriba, las de hoy. Una regla al costado marca el nivel a partir del cual las órdenes nuevas ya no se pueden cumplir dentro del SLA. Debajo, la cuenta: backlog de mañana = backlog de hoy + entradas − salidas.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-4))

Mueve la demanda y la capacidad, y mira cuánto tarda el backlog en salirse del SLA y, lo que suele sorprender más, cuánto tarda en volver.

> **Laboratorio interactivo: El backlog crece**
>
> Mueve la demanda diaria de órdenes de Las Acacias, la capacidad de los técnicos y el día en que llega un pico (por ejemplo, una campaña de ventas o una tormenta). Mira el backlog día por día, la edad de las órdenes y cuántos días tarda en salirse del SLA y en volver a la normalidad cuando la capacidad sube.
>
> Sesenta días de órdenes de instalación de Las Acacias con un SLA de 5 días. Se atiende primero la orden más vieja. Empieza con dos días de trabajo en la cola. Los números son de ejemplo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-lab-1

## Indicadores que se contradicen: más órdenes por día y más reincidencias

Cada indicador de este capítulo se puede mejorar a costa de otro. Es la razón por la que ninguno se publica solo.

- **Más órdenes por día, más reincidencias.** Apurar las instalaciones sube la productividad este mes y la reincidencia el mes que viene.
- **Mejor SLA, peor reincidencia.** Cerrar rápido una reparación sin encontrar la causa cumple el plazo y vuelve a la semana.
- **Mejor cumplimiento de cita, menos citas.** Ofrecer ventanas de toda la mañana sube la puntualidad y baja la satisfacción.
- **Menor costo, peor calidad.** Recortar materiales o tiempo en sitio baja el costo y sube la reincidencia, que a su vez sube el costo, más tarde.
- **Backlog chico, órdenes canceladas.** Un backlog que se achica porque se cancelan órdenes viejas no es un backlog sano.

La solución no es un indicador perfecto sino **pares de contrapeso** (*counterbalancing metrics*): cada indicador de velocidad se publica junto a uno de calidad, cada uno de productividad junto a uno de resultado. Los pares más usados son:

| Indicador | Contrapeso | Lo que el par detecta |
|---|---|---|
| Cumplimiento del SLA de reparación | Reincidencia de reparación | Cierres rápidos que no aguantan |
| Órdenes por técnico por día | Falla temprana de instalación y puntaje de auditoría | Instalaciones apuradas |
| Costo por orden | Satisfacción del cliente y reincidencia | Ahorro que se paga después |
| Cumplimiento de cita | Ancho de ventana y reprogramaciones del operador | Puntualidad comprada con promesas vagas |
| Tamaño del backlog | Órdenes canceladas y edad de las abiertas | Cola que baja por cancelación |

*Diagrama: **Cada indicador con su contrapeso.** Cinco balanzas, tres arriba y dos abajo. En cada una, a la izquierda, un indicador de velocidad, volumen o costo; a la derecha, su contrapeso de calidad o resultado: SLA con reincidencia, órdenes por día con falla temprana, costo con satisfacción, cumplimiento de cita con ancho de ventana, backlog con órdenes canceladas. Debajo de cada balanza, la trampa que el par detecta. La de arriba a la derecha está inclinada: una zona que bajó el costo y subió la reincidencia.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-5))

Con los pares a la vista, el tablero se vuelve una herramienta para encontrar problemas y no para premiar números. En el laboratorio que sigue hay una zona que cumple el SLA mejor que todas. Busca a qué costo.

> **Laboratorio interactivo: Tablero de campo**
>
> Los indicadores de un mes de Fibra Ejemplo por zona y por contratista: cumplimiento del SLA, cumplimiento de cita, resolución en la primera visita, reincidencia, órdenes por técnico por día y costo por orden. Cambia el corte, ordena por cada columna y enciende los contrapesos. Encuentra la zona que cumple el SLA a costa de la reincidencia.
>
> Haz clic en el título de una columna para ordenar. Metas de ejemplo: SLA de reparación de 24 horas en el 90 % de las órdenes, cita cumplida en el 90 %, resolución en la primera visita del 85 %, reincidencia a 15 días por debajo del 10 % y costo por orden de hasta US$ 25 (contando visitas fallidas y repetidas). Los números son de ejemplo para las ocho centrales de Fibra Ejemplo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-lab-2

> **Un caso real.** Un operador FTTH de la región premiaba a sus jefes de zona por el cumplimiento del SLA de reparación. Una zona pasó en tres meses del 78 al 96 % y su jefe recibió el premio dos veces. Cuando el área de calidad agregó la reincidencia al mismo tablero, la zona tenía también la reincidencia más alta de la empresa: los técnicos reiniciaban la **ONT** (*Optical Network Terminal*, terminal de red óptica) del cliente, la orden se cerraba en tiempo y el cliente volvía a llamar a los cuatro días. El premio pasó a calcularse con el par: SLA de reparación y reincidencia a 15 días, con un mínimo en cada uno. La zona bajó al 88 % de SLA y su reincidencia se redujo a la mitad; el costo por reparación, contando las vueltas, también bajó.

## Un tablero que se lee en diez minutos

Volvamos a Fernando y sus diez minutos. Leonor rehízo el tablero con una regla: **un indicador por pregunta y su contrapeso al lado.**

1. ¿Cumplimos los plazos? Cumplimiento del SLA de instalación y de reparación, con la reincidencia al lado.
2. ¿Llegamos a la hora? Cumplimiento de cita, con el porcentaje de reprogramaciones del operador.
3. ¿Resolvemos a la primera? Resolución en la primera visita, con «resuelto y sostenido».
4. ¿Rendimos? Órdenes ponderadas por técnico por día y utilización, con la falla temprana de instalación.
5. ¿Cuánto cuesta? Costo por orden, con la parte de visitas fallidas y repetidas.
6. ¿Qué viene? Backlog por edad y su tendencia.

Cada número tiene su definición escrita, el mes anterior al lado y una marca cuando se sale de la meta. Se puede cortar por zona, por contratista y por tipo de orden, y cada celda lleva a la lista de órdenes que la forman, para que la discusión termine en casos concretos y no en opiniones. Las plataformas del mercado, como Salesforce Field Service, ServiceNow Field Service Management o Dynamics 365 Field Service, traen tableros de este estilo; en un FSM propio, con las dos tablas y una herramienta de análisis basta para empezar.

> **En la práctica.** Si trabajas en atención, el backlog por edad te dice qué prometer: si las reparaciones de la zona tienen tres días de cola, no prometas «mañana». Si trabajas en finanzas, pide el costo por orden con las visitas fallidas y repetidas por separado: ahí está el ahorro que no se ve. Si trabajas en despacho, mira el cumplimiento de cita por ruta, no por técnico. Y si alguien te muestra un indicador que mejoró mucho, pregunta por su contrapeso antes de felicitar.

Lo que te llevas: **cada indicador se lee junto a su contrapeso: velocidad con reincidencia, productividad con calidad, costo con satisfacción.**

### Pruébate

- **¿Por qué se publica el porcentaje de órdenes dentro del SLA y no el tiempo promedio?**
  Respuesta: Porque el promedio esconde a los clientes que esperaron mucho: un promedio de 20 horas puede tener la mitad de las reparaciones en 4 horas y la otra mitad en 36, fuera del plazo.
- **Una reparación se reclama el viernes a las 17:00 y se resuelve el lunes a las 10:00, con horario de campo de lunes a sábado de 8:00 a 18:00. ¿Cuánto tardó en horas corridas y en horas hábiles?**
  Respuesta: 65 horas corridas y 13 horas hábiles (1 el viernes, 10 el sábado y 2 el lunes).
- **¿En qué se diferencian la resolución en la primera visita y la reincidencia?**
  Respuesta: La primera visita mira dentro de la orden (si se resolvió sin volver por la misma orden); la reincidencia mira después del cierre (si hizo falta otra orden en los días siguientes).
- **¿Por qué un cálculo de cumplimiento de cita que solo usa el evento «en sitio» está sesgado?**
  Respuesta: Porque deja afuera las visitas en las que el técnico nunca llegó, que son las peores incumplidas.
- **La demanda es de 30 órdenes por día y la capacidad, de 28. ¿Qué pasa con el backlog en un mes de 30 días?**
  Respuesta: Crece dos órdenes por día: unas 60 órdenes más al final del mes, y la espera de cada cliente nuevo aumenta con él.
- **¿Qué contrapeso se publica junto al cumplimiento del SLA de reparación y por qué?**
  Respuesta: La reincidencia de reparación, porque cerrar rápido sin resolver la causa mejora el SLA y hace volver al cliente a los pocos días.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la ley de Little y qué relación establece entre el backlog, la demanda y el tiempo de espera?
   Pista: busca «ley de Little colas».
2. ¿Qué es un percentil 90 y por qué algunos contratos de servicio fijan plazos con percentiles en lugar de promedios?
   Pista: busca «percentil 90 SLA tiempo de respuesta».
3. ¿Qué es un cuadro de mando integral (*balanced scorecard*) y qué perspectivas propone?
   Pista: busca «Kaplan Norton balanced scorecard perspectivas».
4. ¿Cómo se manejan los feriados y las zonas horarias cuando se calculan horas hábiles en un sistema?
   Pista: busca «numpy busday_count holidays» o «calendario laboral zona horaria».
5. ¿Qué es el OEE (eficacia general de los equipos) de la industria y en qué se parece a la utilización de un técnico?
   Pista: busca «OEE disponibilidad rendimiento calidad».

### Para saber más

- [Gestión de servicio y acuerdos de nivel de servicio, capítulo 10 del curso OSS](https://aaramirez.github.io/oss/10-gestion-de-servicio.html) · lectura
- [Fuerza de campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [NumPy: busday_count, días hábiles entre dos fechas (inglés)](https://numpy.org/doc/stable/reference/generated/numpy.busday_count.html) · referencia
- [Indicador clave de rendimiento (Wikipedia en español)](https://es.wikipedia.org/wiki/Indicador_clave_de_rendimiento) · lectura
