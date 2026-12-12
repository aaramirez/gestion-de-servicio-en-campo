---
titulo: "Optimizar rutas: el problema de ruteo de vehículos en la calle"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 06 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Optimizar rutas: el problema de ruteo de vehículos en la calle

*Jorge tiene doce visitas. ¿En qué orden las hace? Parece una pregunta para resolver con sentido común, y tiene casi quinientos millones de respuestas posibles. Este capítulo explica por qué ordenar visitas es un problema difícil, cómo lo resuelven los programas sin probarlo todo y por qué la mejor ruta no siempre es la más corta.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html.

En el [capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html), Ismael, el despachador de la central Norte, decidió **quién** hace cada orden: a Jorge le tocaron doce visitas en la zona norte de Las Acacias. Ahora falta decidir **en qué orden**. Jorge sale de la central Norte, a unos tres kilómetros de la entrada del barrio, y tiene que pasar por doce casas, cada una con su ventana de cita, su duración y, algunas, con una condición especial: la clienta de la casa 190 solo puede de tarde.

Si Jorge las visita en el orden en que aparecen en la lista, maneja de un extremo al otro del barrio varias veces. Si va siempre a la casa más cercana, mejora, pero puede llegar tarde a una cita que estaba del otro lado. Lo que el FSM le propone cada mañana en la app es una ruta calculada por un programa que resuelve uno de los problemas más estudiados de la matemática aplicada. Este capítulo lo cuenta sin fórmulas: qué es, por qué es difícil, cómo lo resuelven los programas y qué hace falta para que la ruta sirva en la calle y no solo en el papel.

## El cartero y su reparto

> **Imagínalo así.** Piensa en un cartero con cien cartas para una mañana. Si las reparte en el orden en que vienen en la bolsa, cruza el barrio diez veces. Si las ordena antes de salir, calle por calle, hace el mismo reparto en la mitad del tiempo. El cartero con experiencia ni lo piensa: tiene el orden en la cabeza. Pero si un día le agregan veinte cartas certificadas que hay que entregar en mano, unas antes del mediodía y otras después de las tres, su orden de memoria deja de servir y tiene que sentarse a planear. Y si un vecino lo llama a media mañana para que pase de nuevo, planea otra vez, ya en la calle.

El cartero sin certificadas resuelve un problema de **orden**: qué casa va antes de cuál. El cartero con certificadas resuelve un problema de **orden con horarios**. Y si en lugar de un cartero son cuatro, que se reparten las cartas, el problema es de **reparto, orden y horarios** a la vez. Esas tres versiones tienen nombre y son, en ese orden, cada vez más difíciles. Un FSM resuelve casi siempre la tercera.

## Del viajante al ruteo de vehículos con ventanas de tiempo

La versión más simple se llama el **problema del viajante** (*traveling salesman problem*, **TSP**): una persona tiene que visitar una lista de lugares, una vez cada uno, y volver al punto de partida recorriendo la menor distancia posible. Es el cartero sin certificadas, o Jorge si solo le importara manejar poco.

Cuando hay varios vehículos que salen del mismo lugar y se reparten las visitas, el problema se llama **ruteo de vehículos** (*vehicle routing problem*, **VRP**). Ya no se decide solo el orden: también qué visitas le tocan a cada vehículo. En un FSM, cada técnico con su camioneta es un vehículo, y el punto de partida es la central o la bodega.

Cuando cada visita tiene una franja horaria en la que hay que llegar, el problema es un **ruteo de vehículos con ventanas de tiempo** (*vehicle routing problem with time windows*, **VRPTW**). Es el que resuelve un FSM todos los días: la cita de Elena es de 9:00 a 12:00, la de Carmen de 12:00 a 15:00, y llegar antes de la ventana significa esperar en la puerta, mientras que llegar después significa una cita incumplida.

*Diagrama: **Las mismas doce visitas, dos rutas.** Dos veces el mapa de la zona norte de Las Acacias, con sus 16 manzanas en dos filas de ocho y la entrada del barrio arriba, por donde llega la camioneta desde la central Norte. Doce casas marcadas con su número. Arriba, la ruta en el orden en que llegaron las órdenes: la línea cruza el barrio de punta a punta varias veces y se cruza consigo misma. Abajo, la ruta optimizada: recorre las casas en una vuelta sin cruces. Junto a cada título, los kilómetros dentro del barrio (5,36 contra 2,33) y los minutos de manejo y estacionamiento, con la regla de 20 km/h y 3 minutos para estacionar en cada casa.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-1))

La teoría de estos problemas, sus formulaciones y los métodos para resolverlos son del curso [Investigación de operaciones](https://aaramirez.github.io/investigacion-de-operaciones/temario.html), que les dedica sus capítulos de rutas, de programación entera y de heurísticas. Aquí importa lo que el despacho y el técnico necesitan saber: qué datos entran, qué sale, por qué el resultado no es siempre el mismo y qué hace que una ruta calculada falle en la calle.

Lo que entra al programa de rutas, en un FSM, son cinco cosas:

1. **Las visitas**: dónde está cada casa, cuánto dura el trabajo (una instalación de Fibra Ejemplo, una hora y media; una reparación, unos 45 minutos; un retiro, 20) y su ventana de cita.
2. **Los técnicos**: dónde empieza y termina cada uno, su turno, su almuerzo y sus habilidades.
3. **La matriz de tiempos**: cuánto se tarda de cada lugar a cada otro (una sección más abajo).
4. **Las reglas duras**: lo que no se puede violar, como «la reparación de fibra solo la hace quien tiene equipo de empalme».
5. **El objetivo**: qué se quiere minimizar. Casi nunca son solo los kilómetros: suele ser una suma de manejo, citas incumplidas (con un costo muy alto) y horas extra.

Y lo que sale es, para cada técnico, la lista ordenada de sus visitas con la hora estimada de llegada a cada una. Esa lista es la que Jorge ve en su app a las 8:30 ([capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)).

## Por qué no se prueban todas las combinaciones

Si el problema es elegir un orden, ¿por qué no probar todos los órdenes posibles y quedarse con el mejor? Porque son demasiados.

Con tres visitas hay seis órdenes posibles: A-B-C, A-C-B, B-A-C, B-C-A, C-A-B y C-B-A. Con cuatro, 24. Cada visita nueva multiplica: la cantidad de órdenes con *n* visitas es el **factorial** de *n* (se escribe *n*!), el producto 1 × 2 × 3 × … × *n*. Crece así:

| Visitas | Órdenes posibles | Probando mil millones por segundo |
|---|---|---|
| 4 | 24 | instantáneo |
| 8 | 40.320 | instantáneo |
| 12 | 479.001.600 | medio segundo |
| 15 | unos 1,3 billones | 22 minutos |
| 20 | unos 2,4 trillones | 77 años |
| 30 | unos 2,7 × 10³² | mucho más que la edad del universo |

Las doce visitas de Jorge todavía se pueden probar todas con una computadora rápida. Pero el problema de Ismael no son las doce de Jorge: son las treinta del día repartidas entre ocho técnicos, con ventanas. Ahí hay que elegir, además del orden, qué visita va a qué técnico, y el número de combinaciones queda muy por encima de la última fila. Ninguna computadora del mundo lo prueba todo.

*Diagrama: **Cuántas rutas posibles hay.** Barras horizontales en escala logarítmica, una por cantidad de visitas (4, 8, 12, 15, 20 y 30), con la cantidad de órdenes posibles. Cada marca del eje multiplica por mil. Una línea vertical marca lo que una computadora puede probar en un minuto, a mil millones de órdenes por segundo: las barras de 4, 8 y 12 visitas quedan a la izquierda, las de 15, 20 y 30 la cruzan. A la derecha de cada barra, el tiempo que tardaría probarlas todas.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-2))

Los matemáticos tienen una forma precisa de decir esto: el TSP y el VRP son problemas **NP-difíciles** (*NP-hard*), una familia de problemas para los que no se conoce ningún método que encuentre siempre la mejor respuesta en un tiempo razonable cuando el problema crece. No significa que no se puedan resolver bien. Significa que, para problemas grandes, se resuelven **casi** óptimamente, con métodos que no garantizan la mejor respuesta pero encuentran una muy buena en segundos.

Para problemas medianos existe además un camino intermedio: los **métodos exactos** (*exact methods*), como la programación dinámica o la ramificación y acotamiento, que evitan probar combinaciones que ya se sabe que no pueden ganar. Con ellos se resuelve exactamente un día de doce visitas en milisegundos, y un TSP de miles de ciudades con mucha paciencia. Pero en el despacho, donde el plan se rehace varias veces al día, se usan las heurísticas de la sección siguiente.

## Heurísticas que funcionan

Una **heurística** (*heuristic*) es una regla práctica que encuentra una buena respuesta rápido, sin garantizar que sea la mejor. Los programas de rutas combinan dos tipos: las que **construyen** una ruta desde cero y las que **mejoran** una ruta que ya existe.

*Diagrama: **Construir y mejorar.** Tres paneles con las mismas seis casas. En el primero, el vecino más cercano: desde la entrada, la ruta va siempre a la casa más cercana que falta, y al final tiene que volver de lejos; las flechas están numeradas en el orden en que se eligen. En el segundo, la inserción: una ruta de tres casas y una casa nueva que se mete entre las dos vecinas donde menos alarga el recorrido, con el costo de cada lugar posible anotado. En el tercero, el 2-opt: una ruta que se cruza a sí misma, la «X» marcada, y la misma ruta después de invertir el tramo del medio, sin cruce y más corta.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-3))

**El vecino más cercano** (*nearest neighbor*). Desde donde estás, ve a la casa más cercana que te falta; repite hasta terminar. Es lo que hace un técnico con experiencia sin pensarlo, y da rutas razonables, típicamente un 20 a 25 % más largas que la óptima. Su defecto es el final: después de recoger todo lo cercano, las últimas casas quedan dispersas y el regreso es largo.

**La inserción** (*insertion*). Se arranca con una ruta corta y se van agregando casas una por una, cada una en el lugar de la ruta donde menos tiempo agrega. Funciona muy bien con ventanas de tiempo, porque al insertar se puede comprobar si la casa nueva y todas las siguientes siguen llegando a tiempo. Es la base de casi todos los despachos automáticos, y también la forma en que se mete una urgencia en una ruta que ya está en marcha ([capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html)).

**La búsqueda local** (*local search*). Se toma una ruta y se le hacen cambios pequeños: mover una casa a otro lugar, intercambiar dos casas entre técnicos, invertir un tramo. Si el cambio mejora, se queda; si no, se deshace. El cambio más famoso es el **2-opt**: toma dos tramos de la ruta que se cruzan y los «descruza» invirtiendo lo que hay entre ellos. Una ruta sin cruces casi siempre es más corta que una con cruces, y el ojo humano lo ve al instante en un mapa.

La búsqueda local tiene una trampa: puede quedar atascada en una ruta que ningún cambio pequeño mejora, aunque exista una mucho mejor con un cambio grande. A eso se le llama un **óptimo local** (*local optimum*). Las **metaheurísticas** (*metaheuristics*), como la búsqueda tabú o el recocido simulado, son reglas para escapar de esas trampas: a veces aceptan un cambio que empeora, para explorar otra zona. Son lo que hace que un programa de rutas mejore su respuesta mientras más tiempo lo dejas pensar.

Ordénalo tú primero y compara.

> **Laboratorio interactivo: Ordena el reparto**
>
> Toca las casas de Jorge en el mapa de Las Acacias en el orden en que las visitarías, saliendo de la entrada del barrio. Mira los kilómetros y los minutos de tu ruta y compáralos con la del vecino más cercano y con la óptima. Después busca el cruce en tu ruta y piensa qué cambiaría el 2-opt.
>
> Las líneas unen las casas en recta para que se lean; los metros se cuentan por las calles (en una grilla no se va en diagonal). Velocidad de 20 km/h dentro del barrio y 3 minutos para estacionar en cada casa, como en el código de ejemplo del curso. La ida y la vuelta a la central Norte (unos 6 km) son iguales para todas las rutas y no se cuentan.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-lab-1

### Las herramientas: solvers de rutas

Nadie programa estas heurísticas desde cero en un FSM. Se usa un **solver** (*solver*, programa que resuelve), una biblioteca especializada que recibe las visitas, los técnicos, la matriz y las reglas y devuelve las rutas. Hay opciones abiertas y gratuitas, como **OR-Tools** de Google (la de la práctica de este capítulo), VROOM o jsprit, y motores comerciales dentro de las plataformas de campo: las de Salesforce Field Service, Dynamics 365 Field Service y Oracle Field Service traen su propio optimizador de rutas.

Todos funcionan igual en lo esencial: construyen una solución inicial con una heurística, la mejoran con búsqueda local y metaheurísticas durante el tiempo que se les dé, y devuelven la mejor que encontraron. Por eso dos corridas con distinto tiempo pueden dar rutas distintas, y por eso el tiempo de búsqueda es un parámetro que el despacho decide: unos segundos para reacomodar una urgencia; varios minutos para el plan de la noche anterior.

### Práctica (en la terminal): Rutea cuatro técnicos y treinta visitas con OR-Tools

Vas a usar el código de ejemplo del curso, `fsm-ejemplo`, para resolver con OR-Tools el ruteo de las treinta visitas del martes 10 de noviembre en Las Acacias, con ventanas de cita, duraciones por tipo de orden y habilidades, y ver qué pasa cuando le das más tiempo de búsqueda al solver o más técnicos. Necesitas Python 3.11 o más nuevo. Descarga el código de [fsm-ejemplo.zip](https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip), descomprímelo y abre una terminal en la carpeta `fsm-ejemplo`. Si ya preparaste el entorno en un capítulo anterior, empieza por el paso que lo activa.

```
# Windows
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap06.rutas --segundos 1 5 20
python -m cap06.rutas --tecnicos 6
python -m cap06.rutas --tecnicos 6 --rutas

# macOS y Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap06.rutas --segundos 1 5 20
python -m cap06.rutas --tecnicos 6
python -m cap06.rutas --tecnicos 6 --rutas
```

1. Lee `cap06/rutas.py`: arma la matriz de tiempos con la distancia por las calles a 20 km/h, le da a OR-Tools la ventana de cita, la duración y la habilidad de cada visita y el turno de cada técnico, y le permite dejar una visita afuera pagando una multa enorme: esa es una cita incumplida.
2. Corre la primera línea: resuelve con cuatro técnicos (Jorge, Marta, Hugo y Ramón) y con 1, 5 y 20 segundos de búsqueda. Anota los kilómetros y las citas incumplidas de cada fila.
3. Corre la segunda con seis técnicos, y la tercera para ver la ruta de cada uno con su hora de llegada a cada casa.

**Qué observar:** con cuatro técnicos, más tiempo de búsqueda baja un poco los kilómetros (de unos 30,1 a 29,5), pero las cinco citas incumplidas no se mueven: no es un problema de búsqueda, es que cuatro personas no alcanzan para treinta visitas con esas ventanas. Con seis técnicos no queda ninguna afuera, aunque se manejan más kilómetros, porque cada camioneta suma su ida y vuelta a la central Norte. Esa es la idea del capítulo en números: el solver prefiere manejar más antes que incumplir una cita, y cuando ni así le alcanza, lo que falta es gente, no tiempo de cálculo.

## Distancias reales: la matriz de tiempos

Hasta aquí hablamos de «la distancia de una casa a otra» como si fuera obvia. No lo es. La línea recta entre dos puntos del mapa no sirve: los autos no atraviesan manzanas, las calles tienen sentido único, hay que estacionar y a las 8 de la mañana el tránsito no es el de las 11.

Lo que usa el solver es una **matriz de tiempos** (*time matrix*): una tabla con una fila y una columna por cada lugar (la central, cada casa) y, en cada celda, cuántos minutos se tarda de la fila a la columna. Con treinta visitas y la central son 31 × 31 = 961 celdas.

*Diagrama: **De la línea recta a la matriz de tiempos.** A la izquierda, dos casas de Las Acacias, A y B, en manzanas distintas: la línea recta entre ellas mide 300 m, pero por las calles el camino tiene 435 m porque hay que rodear la manzana; con 20 km/h y 3 minutos para estacionar, son unos 4,3 minutos. A la derecha, una matriz de 4 × 4 (la central y las casas 14, 54 y 120) con los minutos de cada lugar a cada otro. Dos celdas resaltadas muestran que la matriz no es simétrica: de la casa 54 a la 120 se tarda 5 minutos y de la 120 a la 54, 7, por una calle de sentido único. Abajo, dos versiones de la misma celda de la central a la casa 14: 12 minutos a las 11:00 y 18 a las 8:00, con tránsito.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-4))

¿De dónde sale la matriz? De un **motor de ruteo** (*routing engine*), un programa que conoce el mapa de calles y calcula el camino más corto entre dos puntos. Hay servicios comerciales, como las API de rutas de Google Maps, HERE o Mapbox, que además conocen el tránsito según la hora; y hay motores abiertos que corren con el mapa libre de **OpenStreetMap**, como OSRM, Valhalla o GraphHopper. Un FSM pide la matriz cada mañana para las visitas del día, y la pide de nuevo cuando el plan cambia.

Tres detalles que separan una ruta de papel de una que funciona:

- **El tiempo de estacionar y caminar.** De la camioneta a la puerta, con la escalera y la caja de herramientas, se van dos o tres minutos que el mapa no ve. Se suman a cada visita.
- **La hora del día.** La misma calle tarda el doble a las 8:00 que a las 11:00. Una matriz que no lo sabe pone las primeras visitas demasiado cerca unas de otras.
- **La asimetría.** Ir de A a B no siempre tarda lo mismo que de B a A: calles de un solo sentido, retornos, cruces sin giro a la izquierda.

### Práctica (en el navegador): Mira la diferencia entre línea recta y camino real

Vas a usar el planificador de rutas de OpenStreetMap, gratuito y sin registro, para comparar la distancia en línea recta con la distancia por las calles en tu propio barrio.

1. Abre [openstreetmap.org](https://www.openstreetmap.org) y busca tu barrio.
2. Toca el ícono de indicaciones (las flechas junto a la caja de búsqueda). Elige dos puntos cercanos, separados por un par de manzanas, y el medio «Coche».
3. Anota la distancia y el tiempo que propone. Cambia el motor de ruteo en la lista (OSRM, GraphHopper, Valhalla) y compara.
4. Invierte el origen y el destino con el botón de las flechas y mira si cambia.
5. Con la herramienta de medir distancias (clic derecho sobre el mapa, «Medir distancia»), mide la línea recta entre los mismos dos puntos.

**Qué observar:** el camino por las calles es casi siempre bastante más largo que la línea recta, y a veces la ida y la vuelta no miden lo mismo por las calles de sentido único. Los distintos motores pueden dar tiempos distintos porque cada uno supone velocidades diferentes. Nada de esto conoce el tránsito de ese momento: es la diferencia entre una matriz «de mapa» y una que sabe la hora.

## Restricciones de la vida real

El problema de los libros tiene visitas y distancias. El de la calle tiene, además, todo esto, y cada cosa es una **restricción** (*constraint*) más para el solver:

- **Ventanas de cita.** La más importante. Una ventana angosta le da al cliente certeza y le quita al solver libertad. El costo se ve claro en el laboratorio de abajo.
- **El almuerzo.** Una pausa de una hora entre las 12:00 y las 14:00, en la que el técnico no está en ninguna casa. Para el solver, es una «visita» sin lugar fijo que dura una hora y tiene ventana.
- **Habilidades.** No todas las visitas las puede hacer cualquiera. Raúl solo hace reparaciones y retiros; la reparación de un empalme pide equipo de fusión. El solver no puede darle a un técnico una visita que no sabe hacer. Este filtro lo hace primero la asignación ([capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html)); el solver lo respeta.
- **Volver a la bodega por material.** Si una camioneta lleva cuatro ONT y el técnico tiene seis instalaciones, en algún momento tiene que pasar por la bodega. El solver puede modelarlo como una **capacidad** (*capacity*) de la camioneta, que se repone en una parada. El stock de la camioneta es tema del [capítulo 9](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html).
- **Prioridades.** Una reparación de un cliente empresa con contrato de cuatro horas pesa más que una instalación que puede pasar a mañana. Se modela con penalizaciones distintas por no atender cada visita.
- **El cliente que solo puede de tarde.** La clienta de la casa 190 tiene ventana de 15:00 a 18:00 aunque viva al lado de la primera visita. La ruta más corta pasaría por su puerta a las 9:30; la que sirve vuelve a las 15:00.

Cada restricción hace la ruta más larga que la del problema de los libros, y eso está bien: el objetivo no es manejar poco, es **cumplir las citas manejando lo menos posible**.

> **Laboratorio interactivo: Ventanas que aprietan**
>
> Treinta visitas de un día en Las Acacias, con sus duraciones. Angosta las ventanas de cita de cuatro horas a una y mira cuántos técnicos hacen falta para cumplirlas todas, cuánto tiempo pasan esperando en las puertas y cuánto manejan. Prueba también qué pasa si las instalaciones duran media hora más.
>
> Treinta visitas (20 instalaciones, 8 reparaciones de 45 min y 2 retiros de 20 min, las duraciones del código de ejemplo) en las 32 manzanas de Las Acacias. Cada cliente tiene una hora preferida y la ventana se centra en ella; el técnico tiene que llegar dentro de la ventana y terminar antes de las 18:00. Las rutas se arman por inserción, como en el capítulo; para simplificar, sin almuerzo y saliendo todos a las 9:00 desde la entrada del barrio.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-lab-2

## Rehacer la ruta durante el día y calcular la hora de llegada

El plan de las 8:30 es el mejor que se pudo hacer con lo que se sabía a las 8:30. A las 10:00 ya cambió algo: una instalación se alargó cuarenta minutos, un cliente no estaba, entró una reparación urgente. El FSM tiene dos formas de reaccionar:

**Reoptimizar.** Volver a correr el solver con lo que queda del día: las visitas que faltan, la posición actual de cada técnico, las citas ya confirmadas. Es poderoso, pero tiene un costo humano: si cada media hora la app le cambia el orden al técnico, el técnico deja de creerle. Por eso los despachos fijan reglas: la visita en curso y la siguiente no se mueven; solo se reoptimiza cuando el atraso supera cierto umbral o cuando entra algo nuevo.

**Insertar.** Cuando entra una urgencia, en lugar de rehacer todo, se busca el técnico y el lugar de su ruta donde la urgencia cabe con menos daño, con la misma heurística de inserción de arriba. Es lo que el [capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html) llama despacho dinámico.

*Diagrama: **Rehacer la ruta y avisar la hora.** Cinco participantes: la app de Jorge, el FSM, el motor de ruteo, el solver y el CRM. ① La app manda «terminé la casa 54» con la hora y la posición: 40 minutos más tarde de lo previsto. ② El FSM detecta que el atraso supera el umbral de 30 minutos. ③ Pide al motor de ruteo los tiempos actualizados desde la posición de Jorge y ④ recibe la matriz. ⑤ Le pide al solver que reordene lo que falta, con la siguiente visita fija, y ⑥ recibe la ruta nueva con las horas estimadas. ⑦ El FSM manda la ruta a la app y ⑧ publica las horas nuevas; el CRM avisa a los clientes cuya hora cambió más de quince minutos. A la derecha, las fases: detectar, recalcular y avisar.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-5))

La **hora estimada de llegada** (*estimated time of arrival*, **ETA**) que ve el cliente sale de esa misma ruta: la hora de fin de la visita anterior más el tiempo de viaje de la matriz. Por eso es tan buena como la ruta. Si la matriz no conoce el tránsito, la ETA de la mañana es optimista; si la duración de las instalaciones está mal estimada, todas las ETA de la tarde se corren. Los operadores que dan ETA confiables recalculan con cada evento de la app (salida, llegada, cierre) y solo avisan al cliente cuando el cambio es grande, para no mandarle diez mensajes. El aviso «el técnico va en camino» lo manda el CRM con la hora que le pasa el FSM ([capítulo 16](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html)).

> **Un caso real.** Un operador FTTH de la región incorporó un optimizador de rutas y, en las primeras semanas, los kilómetros por técnico bajaron mucho, pero las citas incumplidas subieron. Al revisar, encontraron dos causas. La matriz usaba velocidades de mapa sin tránsito, así que las rutas de la mañana eran imposibles. Y la duración de las instalaciones estaba cargada con el promedio de técnicos con experiencia, cuando la mitad de las cuadrillas eran nuevas. Corrigieron las dos cosas: una matriz con tiempos según la hora y duraciones por técnico, aprendidas de los cierres de los últimos meses. Las citas cumplidas volvieron a subir, y los kilómetros quedaron un poco por encima de los de la primera semana. La lección: un optimizador minimiza lo que le pides con los datos que le das; si los datos mienten, la ruta óptima también.

> **En la práctica.** Si atiendes clientes, la hora estimada que ves en el CRM no es un número que alguien escribió: es el resultado de una ruta, y se mueve cuando la ruta se mueve. Antes de prometer «el técnico llega a las 11», mira si la ruta ya se recalculó y cuántas visitas tiene el técnico antes. Y si trabajas en despacho, desconfía de una ruta que se ve perfecta en el mapa a las 7:30: pregúntate si la matriz sabe que a las 8:00 hay tránsito y si las duraciones son las de los técnicos que salen hoy.

Jorge empieza su día con doce visitas en un orden que ningún humano habría calculado de memoria, y lo termina con once en un orden distinto, porque una reparación se alargó y una cita se cayó. Las dos rutas fueron óptimas para lo que se sabía en su momento. La idea del capítulo es esta: **las rutas se optimizan con restricciones reales y se recalculan durante el día; la mejor ruta es la que cumple las citas, no la más corta.**

### Pruébate

- **¿Qué diferencia hay entre el problema del viajante y el ruteo de vehículos con ventanas de tiempo?**
  Respuesta: El viajante es una sola persona que ordena sus visitas para recorrer la menor distancia. El ruteo con ventanas reparte las visitas entre varios vehículos, decide el orden de cada uno y exige llegar a cada casa dentro de su franja horaria.
- **¿Cuántos órdenes posibles hay para visitar cinco casas?**
  Respuesta: 5! = 1 × 2 × 3 × 4 × 5 = 120.
- **¿Por qué un programa de rutas puede dar una ruta mejor si lo dejas pensar diez segundos en lugar de uno?**
  Respuesta: Porque construye una solución inicial con una heurística y después la mejora con búsqueda local y metaheurísticas mientras tenga tiempo; con más tiempo explora más cambios y escapa de más óptimos locales.
- **¿Qué hace el 2-opt?**
  Respuesta: Toma dos tramos de la ruta que se cruzan y los descruza invirtiendo el orden de las visitas entre ellos. La ruta sin cruce casi siempre es más corta.
- **¿Por qué la matriz de tiempos no puede ser la distancia en línea recta?**
  Respuesta: Porque los vehículos van por las calles: rodean manzanas, respetan sentidos únicos, estacionan y sufren el tránsito según la hora. La línea recta subestima el tiempo y hace rutas imposibles.
- **Angostar las ventanas de cita de tres horas a una, ¿qué le cuesta al operador?**
  Respuesta: Más técnicos o menos visitas por técnico: con ventanas angostas los técnicos esperan en las puertas y el solver tiene menos libertad para ordenar, así que hace falta más gente para cumplir las mismas citas.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué significa que un problema sea NP-difícil y qué es la pregunta «P contra NP», uno de los problemas abiertos más famosos de la matemática?
   Pista: busca «P versus NP problemas del milenio».
2. ¿Cómo funciona el algoritmo de Dijkstra, que usan los motores de ruteo para encontrar el camino más corto en un mapa de calles?
   Pista: busca «algoritmo de Dijkstra camino más corto».
3. ¿Qué es el método de ahorros de Clarke y Wright y por qué se sigue usando desde 1964 para repartir visitas entre vehículos?
   Pista: busca «Clarke Wright savings algorithm».
4. ¿Cómo estiman las aplicaciones de mapas el tránsito de una calle en tiempo real con los teléfonos de los conductores?
   Pista: busca «estimación de tráfico datos de teléfonos móviles».
5. ¿Qué es el recocido simulado y de dónde viene su nombre?
   Pista: busca «recocido simulado metalurgia algoritmo».

### Para saber más

- [Problemas de ruteo de vehículos con OR-Tools (Google, inglés)](https://developers.google.com/optimization/routing/vrp) · referencia
- [Ventanas de tiempo en OR-Tools (Google, inglés)](https://developers.google.com/optimization/routing/vrptw) · referencia
- [El problema del viajante, en la Universidad de Waterloo (inglés)](https://www.math.uwaterloo.ca/tsp/) · lectura
- [Planificador de rutas de OpenStreetMap](https://www.openstreetmap.org/directions) · herramienta
- [La fuerza de trabajo en campo, capítulo 9 de «OSS»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
