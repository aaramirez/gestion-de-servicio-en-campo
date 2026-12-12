---
titulo: "Asignación y despacho: la persona correcta para cada orden"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 05 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Asignación y despacho: la persona correcta para cada orden

*Treinta órdenes, ocho técnicos y una mañana que nunca sale como se planeó. Este capítulo muestra cómo decide un FSM quién hace cada orden: primero quién puede, después quién conviene, y qué pasa cuando a las once entra una urgencia que desarma el plan.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html.

Es el martes 10 de noviembre, a las 7:15, en la central Norte de Fibra Ejemplo. Ismael, el despachador, tiene en la pantalla las treinta órdenes del día en Las Acacias: veinte instalaciones, ocho reparaciones y dos retiros, todas con su cita ya agendada ([capítulo 4](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)). Tiene también a ocho personas para hacerlas: seis técnicos propios (Jorge, Marta, Raúl, Camila, Ernesto y Lorena) y las dos cuadrillas de Cuadrillas del Valle, la empresa contratista, que hoy salen con Hugo y con Ramón.

La agenda prometió las citas. Ahora hay que decidir **quién** va a cada una. No es una decisión trivial: Raúl no instala, Ernesto es el único con equipo de empalme, Lorena y Marta trabajan en la zona sur, y las cuadrillas contratistas cobran por orden. Si Ismael se equivoca, una cita se cae porque el técnico no sabe hacer el trabajo, o porque está en la otra punta del barrio, o porque le tocaron tres instalaciones en la misma franja. Y a las once, cuando el plan esté en marcha, va a entrar una urgencia que lo desarma.

Este capítulo cuenta cómo un FSM ayuda a tomar esa decisión: las reglas, la diferencia entre técnicos propios y contratistas, cuánto decide la máquina y cuánto el despachador, cómo se rehace el plan durante el día, cómo se ve la consola de Ismael y por qué repartir bien no es lo mismo que repartir rápido. El orden en que cada técnico visita sus casas es tema del [capítulo 6](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html).

## El jefe de cocina

> **Imagínalo así.** Piensa en la cocina de un restaurante a la hora del almuerzo. Las comandas llegan una tras otra y el jefe de cocina las reparte. No le da el pescado al pastelero, aunque esté libre: se lo da a quien sabe hacerlo. Entre los que saben, elige al que tiene el fogón desocupado, no al que ya tiene cuatro platos en marcha. La mesa del cumpleaños, que pidió hace cuarenta minutos, pasa antes que la que acaba de sentarse. Y si un cliente habitual siempre pide que su carne la haga el mismo cocinero, el jefe lo tiene en cuenta. Cuando a mitad del servicio se quema una olla, el jefe no tira el plan entero: mueve dos o tres comandas y sigue.

En un operador, las comandas son las **órdenes de trabajo** (*work orders*), los cocineros son los técnicos y el jefe de cocina es el **despachador** (*dispatcher*), con el FSM como ayudante. La acción de repartir se llama **asignación** (*assignment*): decidir qué técnico hace cada orden. Y el **despacho** (*dispatch*) es la asignación más todo lo que viene después durante el día: mandarle la orden al técnico, seguirla y rehacer el plan cuando algo cambia. En el [capítulo 3](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html) esto se ve como un cambio de estado: la orden pasa de «agendada» a «asignada» cuando tiene técnico.

## Reglas de asignación: quién puede y quién conviene

Toda asignación, manual o automática, sigue el mismo razonamiento en dos pasos. **Primero se filtra quién puede** hacer la orden: las reglas duras, las que no se negocian. **Después se elige quién conviene** entre los que quedan: las reglas blandas, las que se ponderan.

*Diagrama: **Cómo se elige al técnico de una orden.** Un embudo de izquierda a derecha para una instalación en la casa 308, zona sur, con cita de 8:00 a 11:00. Empiezan los ocho técnicos del día. El filtro de habilidad deja afuera a Raúl y a Ernesto, que no instalan: quedan seis. El de zona deja afuera a Jorge y a Camila, que cubren la zona norte: quedan cuatro (Marta, Lorena, Hugo y Ramón). El de turno no saca a nadie. El de cupo en la franja deja afuera a Lorena, que ya tiene la franja llena: quedan tres. A la derecha, la elección entre los tres que quedan: menor carga del día y, si empatan, el más cerca de su visita anterior. Gana Marta. Abajo de cada filtro, en gris, la regla que lo define.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-diagrama-1))

### Las reglas duras

- **Habilidad** (*skill*). Cada orden pide una habilidad según su tipo ([capítulo 2](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html)): instalar, reparar, retirar, hacer planta externa. Cada técnico tiene una lista de habilidades certificadas. En Fibra Ejemplo, Raúl solo hace reparaciones y retiros; Ernesto hace reparaciones y planta externa, es decir, empalmes en la calle; Lorena instala y hace visitas de factibilidad, pero no repara. Mandar a alguien a hacer un trabajo que no sabe es la forma más rápida de tener una visita fallida y una reincidencia.
- **Zona** (*territory*). Las Acacias está dividida en dos zonas de despacho: `ACA-1`, las manzanas 1 a 16, al norte, y `ACA-2`, las manzanas 17 a 32, al sur. Jorge y Camila cubren el norte; Marta, Lorena y Hugo, el sur; Raúl, Ernesto y Ramón, las dos. La zona no es un capricho: reduce kilómetros, hace que el técnico conozca las cajas y los vecinos, y le da a cada supervisor un territorio claro.
- **Turno** (*shift*). El técnico tiene que trabajar ese día. Camila y Lorena trabajan de martes a sábado, y las cuadrillas contratistas empiezan y terminan una hora antes que los propios.
- **Capacidad** (*capacity*). Al técnico le tiene que caber la orden: en la franja de la cita (tres horas, de las que el código de ejemplo usa 210 minutos contando los traslados) y en el día (ocho horas).

### Las reglas blandas

Entre los que pueden, ¿quién conviene? Aquí entran criterios que se ponderan unos contra otros:

- **Carga del día.** Preferir al que tiene menos trabajo asignado, para repartir parejo y dejar margen a todos.
- **Cercanía.** Preferir al que va a estar más cerca, porque cada minuto de manejo es un minuto sin trabajar. La cercanía exacta depende de la ruta ([capítulo 6](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html)); para asignar basta con estimarla desde la visita anterior.
- **Prioridad.** Las órdenes más urgentes se reparten primero, para que elijan técnico antes de que se llenen los cupos. Una reparación de un cliente empresa con contrato de cuatro horas va antes que una instalación normal, y un retiro, al final.
- **Continuidad** (*continuity*). Mandar al mismo técnico que ya estuvo en esa casa. Conoce la instalación, el cliente lo conoce a él y la visita es más corta. Pero tiene una contracara: si la orden es una reincidencia, mandar al mismo que dejó el problema puede repetirlo, y muchos operadores prefieren justo lo contrario, otro técnico que revise con ojos nuevos ([capítulo 13](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html)).

Las reglas blandas se combinan en un **puntaje** (*score*): cada criterio suma o resta puntos, con un peso que el operador decide, y gana el técnico con mejor puntaje. Cambiar los pesos cambia el carácter del despacho: con mucho peso en la cercanía, los técnicos manejan poco pero algunos terminan sobrecargados; con mucho peso en la carga, se reparte parejo pero se maneja más.

### Práctica (en la terminal): Un asignador por reglas contra el despachador

Vas a usar el código de ejemplo del curso, `fsm-ejemplo`, para correr un asignador por reglas sobre las treinta órdenes del martes 10 de noviembre y compararlo con la asignación manual que hizo el despachador ese día. Necesitas Python 3.11 o más nuevo. Descarga el código de [fsm-ejemplo.zip](https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip), descomprímelo y abre una terminal en la carpeta `fsm-ejemplo`. Si ya preparaste el entorno en un capítulo anterior, empieza por el paso que lo activa.

```
# Windows
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap05.asignador
python -m cap05.asignador --dia 2026-11-17

# macOS y Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap05.asignador
python -m cap05.asignador --dia 2026-11-17
```

1. Lee `cap05/asignador.py`: aplica los filtros en orden (habilidad, zona, turno, cupo en la franja y carga del día) y, entre los que quedan, elige al de menor carga y, si empatan, al más cercano. Las órdenes se reparten por prioridad y después por hora de la cita.
2. Mira la tabla: para cada técnico, cuántas órdenes y minutos le dio el despachador y cuántos le da el asignador, y qué reglas rompió la asignación manual.
3. Mira la lista final: las órdenes que el asignador no pudo asignar y la regla que las dejó afuera.
4. Córrelo con otro día y compara.

**Qué observar:** el asignador cambia de técnico a más de la mitad de las órdenes, y la asignación manual rompe alguna regla que el programa nunca rompería: una orden fuera de la zona del técnico y una franja con más trabajo del que cabe. Pero el asignador deja dos instalaciones de la zona sur sin técnico, porque a las 8:00 ya no queda nadie con cupo en esa franja: el despachador las resolvió estirando la franja de alguien, algo que una regla estricta no se permite. Fíjate también en Ernesto: el asignador le da casi nada, porque solo puede reparar, y a él hay que guardarlo para lo que solo él sabe hacer.

## Cuadrillas propias y contratistas

Casi ningún operador hace todo el trabajo de campo con técnicos propios. La demanda sube y baja (una campaña comercial, una tormenta, el lanzamiento de un barrio nuevo), y tener personal propio para el pico significa tenerlo parado en el valle. La salida habitual es una mezcla: un núcleo de técnicos propios y una o varias empresas **contratistas** (*contractors*) que absorben el resto. En Las Acacias, Fibra Ejemplo trabaja con Cuadrillas del Valle, que tiene dos cuadrillas en el barrio.

Para el FSM, un contratista es un técnico más con cuatro diferencias que cambian la asignación:

- **Cupos** (*quotas*). El contrato suele garantizarle al contratista un mínimo de órdenes por día o por semana, y fijar un máximo. Si el despachador le da menos del mínimo, el operador paga igual; si le da más del máximo, el contratista no responde por la calidad. El asignador tiene que respetar ese piso y ese techo.
- **Tarifas** (*rates*). El técnico propio cuesta lo mismo haga tres órdenes o cinco; el contratista cobra **por orden cerrada**, según una tabla de precios por tipo de trabajo que en el sector se llama **baremo**. Por eso, en un día flojo conviene llenar primero a los propios, y en un día cargado, a los contratistas. La liquidación de lo que se le paga es del curso [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html).
- **Zonas y habilidades por contrato.** Lo que el contratista puede hacer y dónde lo dice el contrato, no su currículum. Hugo, de Cuadrillas del Valle, instala, repara y retira en la zona sur; Ramón instala y hace planta externa en las dos zonas.
- **Lo que ve del sistema.** El contratista no entra al FSM como un empleado.

*Diagrama: **La misma orden, vista por el despachador y por el contratista.** Dos tarjetas de la misma instalación, una al lado de la otra. A la izquierda, la del despachador de Fibra Ejemplo: cliente, teléfono, dirección, plan y precio, historia de pagos, historia de visitas con sus técnicos, puerto y caja NAP, seriales, notas internas y el costo de la orden. A la derecha, la del portal del contratista: solo cliente, teléfono, dirección, ventana, caja NAP y puerto, materiales y el checklist. En gris, tachados, los campos que el contratista no ve: el plan y el precio, la historia de pagos, las notas internas y los técnicos de otras empresas. Abajo, una línea: el contratista ve lo que el trabajo necesita, y sus técnicos usan la misma app que los propios.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-diagrama-2))

El contratista entra por un **portal de contratista** (*contractor portal*): una vista del FSM filtrada que le muestra solo las órdenes que le asignaron, con los datos justos para hacerlas. Sus técnicos usan la misma app que los propios ([capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)), con el mismo checklist y las mismas evidencias obligatorias: si no fuera así, la calidad del trabajo contratado sería invisible. Lo que el contratista no ve es lo que no necesita: el plan y el precio del cliente, su historia de pagos, las órdenes de otros contratistas. Es una regla de protección de datos y también una de negocio: un contratista que ve todas las órdenes del barrio puede llevarse clientes. Cómo se mide la calidad de cada contratista y qué se hace cuando falla es tema del [capítulo 14](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html).

## Asignación manual, asistida y automática

¿Quién aprieta el botón? Hay tres niveles, y casi todos los operadores pasan por los tres, en ese orden, a medida que confían en sus datos:

- **Manual.** El despachador asigna cada orden arrastrándola a un técnico en la pantalla. El FSM solo muestra la información: el mapa, la carga de cada uno, sus habilidades. Funciona con pocos técnicos y un despachador con experiencia, que conoce a cada persona mejor que cualquier regla. Su límite es la escala y la memoria: con treinta órdenes y ocho técnicos, alguien termina fuera de zona o con una franja imposible, como vimos en la práctica.
- **Asistida.** El FSM propone un técnico para cada orden, con su puntaje y la razón («Marta: tiene la habilidad, está en zona, le quedan 90 minutos en la franja»), y el despachador acepta, cambia o rechaza. Es el punto de equilibrio de muchos operadores: la máquina hace la cuenta, la persona pone el criterio.
- **Automática.** El FSM asigna solo, por reglas o con un optimizador, y el despachador interviene únicamente en las excepciones: las órdenes que no tienen candidato, las urgencias, los conflictos. Es la más rápida y la que mejor escala, y la más peligrosa si los datos están mal: un técnico con una habilidad mal cargada recibe órdenes que no sabe hacer, todo el día, sin que nadie lo note.

La máquina es mejor en lo que es cuenta: respetar todas las reglas duras a la vez, no olvidar ninguna orden, repartir parejo y recalcular en segundos. La persona es mejor en lo que no está en los datos: que Hugo tuvo un problema con ese cliente el mes pasado, que la calle de la casa 460 está cortada por una obra, que Camila está aprendiendo y conviene darle una instalación sencilla. Por eso incluso el despacho automático más avanzado deja al despachador la última palabra en las excepciones.

Cuando la asignación automática no es por reglas sino con un optimizador, el problema tiene nombre en la matemática: es un **problema de asignación** (*assignment problem*), emparejar trabajos con personas al menor costo total, y se resuelve con métodos clásicos como el método húngaro. En la práctica, los FSM lo resuelven junto con las rutas, porque el costo de darle una orden a un técnico depende de dónde estarán sus otras visitas ([capítulo 6](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html)). La teoría está en el curso [Investigación de operaciones](https://aaramirez.github.io/investigacion-de-operaciones/temario.html).

Prueba tú a hacer de Ismael.

> **Laboratorio interactivo: Despachador**
>
> Asigna las treinta órdenes del martes en Las Acacias a los seis técnicos propios y a las dos cuadrillas contratistas, con el selector de cada orden. Mira cuántas citas se cumplen, cuántas horas extra aparecen, cuántos kilómetros se manejan y qué reglas se rompen. Compara tu asignación con la del despachador y con la del asignador por reglas.
>
> Datos del martes 10 de noviembre del código de ejemplo. Duraciones: instalación 90 min, reparación 45, retiro 20. Cada técnico sale de la central Norte al empezar su turno (propios 8:00 a 17:00, contratistas 7:00 a 16:00), hace sus órdenes en el orden de sus citas y vuelve; 20 km/h y 3 minutos para estacionar. Una cita se cumple si llega antes de que termine su ventana de 3 horas. Baremo de ejemplo de Cuadrillas del Valle: instalación US$ 35, reparación US$ 25, retiro US$ 12.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-lab-1

## Despacho dinámico: cuando el día cambia

El plan de las 7:15 es el mejor que se pudo hacer con lo que se sabía a las 7:15. Antes del mediodía ya cambió. Las tres cosas que pasan casi todos los días son estas:

**Entra una urgencia.** A las 11:00, el Colegio Los Álamos, un cliente empresa en la zona sur de Las Acacias con un contrato de reparación en cuatro horas, se queda sin servicio. El ticket técnico lo abre el sistema de tickets a partir de una alarma del **NMS** (*Network Management System*, sistema de gestión de red) o de la llamada del colegio ([curso NMS](https://aaramirez.github.io/nms/temario.html)), y le pide una orden de trabajo al FSM. Hay que tener a alguien en el colegio antes de las 15:00. Pero todos los técnicos con la habilidad están ocupados con citas de clientes que también esperan.

**Un técnico se retrasa.** Jorge se demoró 40 minutos en una instalación porque la acometida tuvo que pasar por un techo. Su siguiente cita vence a las 11:00 y no va a llegar. ¿Se espera, se le pasa la cita a otro, o se llama al cliente para correrla?

**Una orden se cae.** El cliente de las 14:00 de Marta llamó para cancelar, o Marta llegó y no había nadie ([capítulo 4](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)). Queda un hueco de hora y media que conviene llenar con algo útil: adelantar una orden de mañana o tomar una urgencia.

*Diagrama: **La urgencia de las 11:00, de la alarma a la puerta del colegio.** Cinco participantes: el sistema de tickets, el FSM, Ismael en su consola, la app de Hugo y el CRM. ① El sistema de tickets pide una orden de reparación para el Colegio Los Álamos, prioridad urgente, con vencimiento a las 15:00. ② El FSM busca los técnicos que pueden y calcula, para cada uno, el costo de meter la urgencia en su día: qué citas se correrían y cuáles se caerían. ③ Le propone a Ismael las tres mejores opciones. ④ Ismael elige a Hugo, que está en la zona sur. ⑤ El FSM inserta la orden en la ruta de Hugo, después de la visita en curso, y ⑥ la manda a su app. ⑦ El FSM avisa al CRM las horas nuevas de las dos citas de Hugo que se corren, y ⑧ el CRM avisa a esos clientes. A la derecha, las fases: pedir, decidir, insertar y avisar.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-diagrama-3))

En los tres casos el despachador hace lo mismo que el jefe de cocina con la olla quemada: **no tira el plan, lo remienda.** La herramienta es la **inserción** (*insertion*) del capítulo 6: para cada técnico posible, el FSM calcula qué pasa si mete la urgencia en su día, en el mejor lugar de su ruta. Mira cuánto se corren las visitas siguientes y, sobre todo, cuáles se salen de su ventana. A eso se le llama **efecto en cadena** (*knock-on effect*): mover una orden empuja a la siguiente, que empuja a la siguiente, hasta que una se cae.

Tres reglas sensatas evitan que el remiendo empeore las cosas:

- **No mover lo que ya está en marcha.** La visita en curso y la siguiente, si el técnico ya va en camino, no se tocan. Cambiarle la ruta a alguien que está estacionando frente a una casa solo genera confusión.
- **Preferir el hueco al empujón.** Si alguien tiene un hueco (una orden que se cayó, un técnico que terminó temprano), se usa primero. Empujar las citas de otro es el último recurso.
- **Avisar al cliente que se corre, antes de que llame.** Si una cita se va a correr más de quince minutos o se va a caer, el cliente tiene que enterarse por el operador, no por la espera ([capítulo 16](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html)).

> **Laboratorio interactivo: Entra una urgencia**
>
> A las 11:00 entra una reparación urgente del Colegio Los Álamos, que vence a las 15:00. Elige a qué técnico se la das y mira qué citas suyas se corren y cuáles se caen en cadena, si llega a tiempo al colegio y si termina con horas extra. Busca la opción que cumple el contrato con menos daño.
>
> El plan de la mañana es la asignación del despachador del martes 10 de noviembre (laboratorio anterior). La urgencia entra a las 11:00: el Colegio Los Álamos, en la manzana 31 de la zona sur, contrato de reparación en 4 horas; la reparación lleva una hora y media, porque hay que cambiar el equipo del colegio. Se inserta después de la visita en curso del técnico; las visitas siguientes se corren. Una cita llega tarde si el técnico llega después del final de su ventana de 3 horas.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-lab-2

## La consola del despachador

Todo lo anterior pasa en una pantalla. La **consola de despacho** (*dispatch console*) es la herramienta de trabajo de Ismael, y en todas las plataformas del mercado tiene las mismas tres piezas.

*Diagrama: **La consola de Ismael a las 11:05.** Tres paneles. Arriba a la izquierda, el mapa de Las Acacias con sus dos zonas, un ícono de camioneta por técnico con su color y las órdenes del día como puntos: grises las pendientes, del color del técnico las asignadas, con un círculo las cerradas, y un rombo rojo la urgencia del Colegio Los Álamos sin asignar. Arriba a la derecha, las alertas: «urgente sin asignar, vence 15:00», «Jorge: la cita de las 11:00 va a llegar tarde» y «el teléfono de Raúl no sincroniza desde las 10:40». Abajo, ocupando todo el ancho, el tablero de Gantt: una fila por técnico, de 7:00 a 17:00, con un bloque por orden en el color de su tipo, el viaje entre bloques en gris, una línea vertical en la hora actual y, en la fila de Jorge, un bloque que se pasó de su ventana marcado en rojo.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-diagrama-4))

- **El mapa** muestra dónde está cada técnico, según la última posición que mandó su app, y dónde están las órdenes, con un color por estado. Sirve para las decisiones de cercanía: quién está más cerca de la urgencia.
- **El tablero de Gantt** (*Gantt chart*), llamado así por el ingeniero que lo popularizó hace más de un siglo, muestra el día como barras sobre una línea de tiempo: una fila por técnico, un bloque por orden. Es la vista de la carga: quién está lleno, quién tiene un hueco, qué bloque se va a salir de su ventana. En muchas consolas, asignar o mover una orden es arrastrar su bloque de una fila a otra.
- **Las alertas** son la lista de lo que necesita atención ahora. Una buena consola no avisa de todo: avisa de lo que va a salir mal si nadie hace nada. La más útil es la **alerta de atraso** (*late alert*): la hora estimada de llegada del técnico a su siguiente cita ya pasa el final de la ventana. Llega antes del incumplimiento, cuando todavía se puede reasignar o avisar al cliente.

Una alerta más, que se olvida a menudo: **la hora de la última sincronización** de cada teléfono. Si la app de un técnico no habla con el servidor desde hace veinte minutos (un sótano, una zona sin cobertura), su posición y sus estados en la consola son viejos, y una urgencia que se le asigne no la va a ver hasta que vuelva la señal ([capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)). Ismael no debería contar con él sin llamarlo.

Las plataformas comerciales llaman a esta pantalla de distintas formas (la *Dispatcher Console* de Salesforce Field Service, el *Schedule Board* de Dynamics 365 Field Service, la consola de despacho de Oracle Field Service), pero las tres piezas son las mismas. En las abiertas, Odoo Field Service ofrece una vista de mapa y otra de Gantt, y ERPNext una agenda por técnico.

## Equidad y carga

Queda una pregunta que los algoritmos no se hacen solos: ¿es justo el reparto?

En todo equipo hay un técnico mejor que los demás. Resuelve más rápido, no reincide, los clientes lo felicitan. La tentación, para el despachador y para el algoritmo, es darle a él todo lo difícil: las reparaciones raras, los clientes empresa, las instalaciones en edificios complicados. Funciona un tiempo. Después ese técnico se cansa, se enferma o se va a la competencia, y el equipo descubre que nadie más aprendió a hacer lo difícil. Al revés, el técnico nuevo que solo recibe instalaciones sencillas nunca aprende las otras.

La **equidad** (*fairness*) en el despacho tiene tres dimensiones que conviene mirar por separado:

- **Cantidad.** Horas asignadas por día y por semana. Es la más fácil de medir y la que el asignador por reglas ya equilibra con la regla de menor carga.
- **Dificultad.** No es lo mismo un retiro de veinte minutos que una reparación intermitente de un cliente empresa. Algunos operadores le ponen a cada tipo de orden un puntaje de dificultad y vigilan que la suma semanal no se dispare para nadie.
- **Oportunidad.** Quién recibe las órdenes que enseñan, quién recibe las que pagan mejor (para los contratistas que cobran por orden, eso es su sueldo) y quién siempre termina en la zona más lejana.

Un algoritmo de asignación no es neutral: hace lo que dicen sus pesos. Si el único objetivo es cumplir citas al menor costo, va a sobrecargar al que nunca falla. Por eso los buenos FSM permiten agregar la equidad como un criterio más del puntaje y muestran, en la consola, la carga y la dificultad acumulada de cada técnico en la semana. Y por eso Leonor, la supervisora de campo de la zona Norte, revisa ese tablero cada viernes, no solo los indicadores de cumplimiento ([capítulo 15](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html)).

> **Un caso real.** Un operador FTTH de la región pasó de la asignación manual a una automática por puntaje, con mucho peso en la cercanía y en la tasa histórica de éxito de cada técnico. Las primeras semanas, las citas cumplidas y la resolución en la primera visita subieron. A los dos meses, tres de los mejores técnicos pidieron cambio de área o renunciaron: el algoritmo les daba todas las reparaciones difíciles porque eran los que mejor las resolvían, y sus días eran mucho más pesados que los del resto por el mismo sueldo. El operador agregó un tope semanal de dificultad por técnico y una regla que reservaba algunas órdenes complejas para los técnicos en formación, acompañados. El cumplimiento bajó un poco el primer mes y se recuperó cuando los nuevos aprendieron. La lección: el despacho optimiza lo que se le pide, y si no se le pide equidad, la consume.

> **En la práctica.** Si trabajas en atención y un cliente pregunta «¿por qué no viene el mismo técnico de la otra vez?», la respuesta casi siempre está en las reglas: otra zona, otra habilidad, otro turno, o la decisión deliberada de que una reincidencia la revise otra persona. Si trabajas con contratistas, la pregunta que más vale hacerse no es si cumplen sus órdenes, sino qué órdenes les están llegando: un contratista que solo recibe lo que sobra, en las zonas más lejanas y a las horas más incómodas, va a tener peores indicadores aunque trabaje igual de bien.

A las 17:00, Ismael cierra el día con treinta órdenes completadas, contando la reparación del Colegio Los Álamos, que Hugo terminó a las 12:37, con más de dos horas de margen sobre el contrato. El precio fue un retiro de Hugo que la urgencia empujó fuera de su ventana: el cliente recibió el aviso a tiempo y eligió pasarlo al miércoles. Ninguna de esas decisiones fue perfecta, y todas siguieron el mismo orden. La idea del capítulo es esta: **primero se filtra quién puede (habilidad y zona), después se elige quién conviene (carga, distancia y prioridad), y el plan se rehace cuando el día cambia.**

### Pruébate

- **¿Cuál es la diferencia entre una regla dura y una regla blanda de asignación? Da un ejemplo de cada una.**
  Respuesta: La regla dura no se puede romper y filtra quién puede hacer la orden (habilidad, zona, turno, capacidad). La blanda se pondera para elegir entre los que pueden (carga, cercanía, prioridad, continuidad).
- **Una instalación de la zona sur con cita a las 8:00 se queda sin técnico en el asignador por reglas, aunque hay técnicos en la zona. ¿Qué regla la dejó afuera y qué puede hacer el despachador?**
  Respuesta: El cupo en la franja: todos los que pueden ya tienen las 8:00 llena. El despachador puede estirar la franja de alguien, pasarle la orden a un contratista con margen o llamar al cliente para correr la cita.
- **¿Por qué conviene llenar primero a los técnicos propios en un día flojo y a los contratistas en uno cargado?**
  Respuesta: Porque el técnico propio cuesta lo mismo haga más o menos órdenes, mientras que el contratista cobra por orden cerrada; respetando, eso sí, el mínimo de órdenes que garantiza su contrato.
- **¿Qué ve el contratista de una orden y qué no?**
  Respuesta: Ve lo que el trabajo necesita: cliente, dirección, ventana, caja y puerto, materiales y checklist. No ve el plan ni el precio, la historia de pagos, las notas internas ni las órdenes de otras empresas.
- **¿Qué es el efecto en cadena en el despacho dinámico?**
  Respuesta: Que meter una urgencia en el día de un técnico corre sus visitas siguientes, y cada una empuja a la otra, hasta que alguna se sale de su ventana y se cae.
- **¿Por qué la consola debe mostrar la hora de la última sincronización de cada teléfono?**
  Respuesta: Porque si la app no sincroniza, la posición y los estados de ese técnico son viejos, y una orden que se le asigne no le llega hasta que vuelva la señal.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo funciona el método húngaro para resolver un problema de asignación y quién lo publicó?
   Pista: busca «método húngaro Kuhn 1955».
2. ¿Quién fue Henry Gantt y para qué se usaron sus diagramas por primera vez?
   Pista: busca «Henry Gantt historia diagrama».
3. ¿Qué dice la ley laboral de tu país sobre la tercerización de servicios y la responsabilidad de la empresa que contrata por los trabajadores del contratista?
   Pista: busca «tercerización laboral responsabilidad solidaria» y el nombre de tu país.
4. ¿Qué es un sesgo algorítmico y cómo puede aparecer en un sistema que reparte trabajo entre personas?
   Pista: busca «sesgo algorítmico gestión algorítmica del trabajo».
5. ¿Qué es un baremo de precios en los contratos de obras y servicios, y cómo se arma?
   Pista: busca «baremo de precios unitarios contrato de servicios».

### Para saber más

- [Problemas de asignación con OR-Tools (Google, inglés)](https://developers.google.com/optimization/assignment) · referencia
- [La fuerza de trabajo en campo, capítulo 9 de «OSS»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Vigilar, atender y reparar, capítulo 7 de «Arquitectura de los sistemas de un telco»](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html) · lectura
- [Módulo abierto de servicio en campo de la OCA para Odoo (GitHub)](https://github.com/OCA/field-service) · código
