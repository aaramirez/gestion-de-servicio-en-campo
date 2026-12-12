---
titulo: "Del caso a la casa del cliente: qué es un sistema de servicio en campo"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 01 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Del caso a la casa del cliente: qué es un sistema de servicio en campo

*Entre la venta y el cliente navegando hay una persona con una camioneta y una ventana de cita. Este capítulo presenta el sistema que decide quién va, cuándo, con qué y cómo se cierra cada visita, y dibuja su frontera con el CRM, el OSS, el NMS y el ERP.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html.

Es martes, son las 7:30 y Ismael ya está sentado frente a tres pantallas en la central Norte de Fibra Ejemplo. Es el despachador de la zona: la persona que reparte el trabajo de la calle. En la pantalla del medio tiene el mapa del barrio Las Acacias con 30 puntos de colores: veinte instalaciones nuevas, ocho reparaciones y dos retiros de equipos. En la de la izquierda, una fila por técnico, con sus horas del día. En la de la derecha, las alertas.

A las 8:40 aparece la alerta número 31. Un camión de mudanzas enganchó el cable aéreo que llega a la caja de la manzana 27 y lo cortó: las casas conectadas a esa caja se quedaron sin servicio. Veinte minutos después, un vecino llama al centro de atención y lo atiende Lucía. Para entonces el sistema ya sabe que no hace falta mandar a nadie a su casa: hace falta una cuadrilla con equipo de empalme frente a la caja, y le toca a Ismael conseguirla sin que se caigan las citas de la mañana.

Lo que Ismael tiene delante es un **FSM** (*Field Service Management*, gestión de servicio en campo): el sistema que organiza el trabajo de las personas que salen a la calle. Este curso lo recorre entero, desde el tipo de orden hasta la reincidencia, y muestra cómo se construye uno. Este primer capítulo dibuja el mapa: qué hace, qué no hace, quién lo usa y cómo se ve un día de trabajo en Las Acacias.

## La torre de control

> **Imagínalo así.** Piensa en la torre de control de un aeropuerto. La torre no fabrica aviones ni vende pasajes; tampoco carga las maletas ni cobra el combustible. Lo que hace es decidir quién despega, cuándo y por qué pista, y seguir a cada avión hasta que aterriza. Si una pista se cierra por una tormenta, rehace el plan en minutos. Y cuando el avión llega, anota la hora real de llegada, porque con esas horas se mide si el aeropuerto cumple.

Un FSM es la torre de control del trabajo en la calle. No vende el servicio, no configura la red, no factura ni compra los equipos. Decide **quién va, cuándo, con qué y cómo quedó** cada visita, y sigue cada una desde que se crea hasta que se cierra.

La unidad de trabajo del FSM es la **orden de trabajo** (*work order*): una visita de un técnico a un lugar para hacer algo concreto. Instalar la ONT de una casa nueva es una orden de trabajo. Cambiar un latiguillo pisado también. Empalmar un cable cortado en la calle, también. Cada orden tiene una dirección, una ventana de tiempo, una habilidad que hace falta, unos materiales y, al final, un resultado.

El mercado le da al sistema dos nombres que conviene reconocer. **FSM** es el más común entre los proveedores de software. **WFM** (*Workforce Management*, gestión de la fuerza de trabajo) es el que usan muchos operadores de telecomunicaciones para el mismo sistema, aunque en un centro de llamadas WFM quiere decir otra cosa: planificar los turnos de los agentes. En este curso decimos FSM.

*Diagrama: **Dónde estamos.** Tres franjas. Arriba, los sistemas del negocio que piden trabajo al FSM: el CRM, con el caso del cliente; el OSS, con la orden de servicio; el sistema de tickets y el NMS, con la falla técnica. Al centro, el FSM, que convierte cada pedido en una orden de trabajo, la agenda y la despacha; a su derecha, el ERP, que recibe lo que se consumió y lo que hay que pagar. Abajo, la calle: la app del técnico y la casa del cliente. Las flechas que bajan son pedidos de visita; las que suben, resultados. Este curso vive en la caja del centro y en la app.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-1))

## Lo que hace un FSM

Un FSM hace ocho trabajos. Cada uno tiene su capítulo en el curso, y conviene verlos juntos una vez, en el orden en que le pasan a una visita.

**Antes de salir:**

1. **Órdenes de trabajo.** Recibe el pedido de otro sistema y lo convierte en una orden con su tipo: instalación, reparación, retiro y los demás del [capítulo 2](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html). Cada tipo trae su plantilla de datos obligatorios, su duración y su habilidad. El [capítulo 3](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html) sigue a la orden por sus estados.
2. **Agenda.** Calcula cuántas visitas caben por zona, por habilidad y por **franja** o **ventana de cita** (*time slot*), el intervalo de horas en que el técnico se compromete a llegar, y le ofrece al cliente solo las que se pueden cumplir ([capítulo 4](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)).
3. **Despacho.** Asigna cada orden a una persona que sepa hacerla, que esté en la zona y que tenga tiempo (capítulo 5). En inglés se dice *dispatch*, y de ahí sale **despachador** (*dispatcher*), el puesto de Ismael.
4. **Rutas.** Ordena las visitas del día de cada técnico para cumplir las ventanas manejando lo menos posible (capítulo 6).

**En la casa del cliente:**

5. **La app del técnico.** Lleva la orden al teléfono del técnico, lo guía con una lista de pasos, recoge fotos, mediciones y la firma del cliente, y funciona sin señal (capítulos 7 y 8).
6. **Materiales en campo.** Sabe qué lleva cada camioneta, descuenta lo que se instala y sigue lo que se retira, serial por serial (capítulo 9).

**Después:**

7. **Cierre.** Registra qué pasó con códigos que sirvan para medir, y devuelve el resultado al sistema que pidió la visita (capítulo 10).
8. **Calidad.** Revisa una muestra del trabajo, decide garantías, mide las reincidencias y los indicadores (capítulos 11 a 15).

*Diagrama: **Los ocho trabajos de un FSM en la vida de una visita.** De izquierda a derecha, tres tramos: antes de salir (órdenes, agenda, despacho y rutas), en la casa del cliente (app del técnico y materiales) y después (cierre y calidad). Cada trabajo lleva el número de capítulo donde se ve a fondo. La flecha de abajo vuelve del final al principio: lo que la calidad descubre (una reincidencia, un paso del checklist que falta) cambia cómo se crean y se agendan las órdenes siguientes.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-2))

Fíjate en que solo dos de los ocho trabajos ocurren en la casa del cliente. El resto pasa en una oficina o dentro del sistema. Por eso un FSM malo se nota en la calle aunque su problema esté en otra parte: un técnico que llega tarde casi nunca es un técnico lento, sino una ruta mal hecha o una agenda que prometió más de lo que había.

Si alguna vez miraste el código abierto de un FSM, ya viste estos trabajos con otros nombres. La siguiente práctica lo muestra en un proyecto real.

### Práctica (en el navegador): Los módulos de un FSM de código abierto

La **OCA** (*Odoo Community Association*, asociación de la comunidad de Odoo) mantiene en GitHub un FSM abierto para Odoo, dividido en módulos. Vas a mirar la lista, sin instalar nada, y ubicar cada módulo en uno de los ocho trabajos.

1. Abre `https://github.com/OCA/field-service/tree/18.0` en el navegador. Cada carpeta que empieza por `fieldservice` es un módulo.
2. Busca estos: `fieldservice`, `fieldservice_calendar`, `fieldservice_skill`, `fieldservice_route`, `fieldservice_stock`, `fieldservice_stage_validation`, `fieldservice_equipment_warranty` y `fieldservice_subcontracting`. El nombre en inglés suele bastar: *calendar* es calendario, *skill* es habilidad, *route* es ruta, *stock* es inventario, *warranty* es garantía, *subcontracting* es subcontratación.
3. Anota al lado de cada uno a cuál de los ocho trabajos corresponde.
4. Busca ahora `fieldservice_crm`, `fieldservice_account` y `fieldservice_sale`. Abre el `README.rst` de uno de ellos y lee el primer párrafo.

**Qué observar:** el módulo base, `fieldservice`, solo trae las órdenes, los lugares y los técnicos; la agenda, las rutas, las habilidades y el inventario son módulos aparte que cada empresa agrega según lo que necesita. Los tres módulos del último paso no agregan funciones de campo: son **puentes** hacia el CRM, la contabilidad y las ventas, porque esas cosas viven en otros sistemas. Es la misma frontera que dibuja la sección siguiente.

## Lo que no hace

Tan importante como saber qué hace el FSM es saber qué no hace. Un operador tiene otros sistemas, cada uno dueño de un dato, y el FSM les pide o les entrega cosas sin quedarse con ellas.

| Sistema | De qué es dueño | Qué le pide o le entrega al FSM | Curso |
|---|---|---|---|
| **CRM** (*Customer Relationship Management*, gestión de la relación con el cliente) | El caso del cliente, su ficha y los avisos que recibe | Pide una visita cuando un caso la necesita; recibe el estado de la orden para mostrarlo y avisarle al cliente | [Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html) |
| **OSS** (*Operations Support Systems*, sistemas de soporte a la operación) | La orden de servicio, el inventario de red y la activación | Pide la tarea de campo de un alta o una baja; recibe el serial instalado, el puerto usado y la potencia medida | [OSS](https://aaramirez.github.io/oss/temario.html) |
| **NMS** (*Network Management System*, sistema de gestión de red) y sistema de tickets | Las alarmas de la red y el ticket técnico de cada falla | Pide la visita de reparación; recibe el resultado para resolver el ticket | [NMS](https://aaramirez.github.io/nms/temario.html) |
| **ERP** (*Enterprise Resource Planning*, planificación de recursos de la empresa) | La contabilidad, las compras y el costo de cada equipo | Recibe los materiales consumidos, los equipos recuperados y las órdenes para pagar a los contratistas | [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html) |

Una forma fácil de recordar la frontera: **el FSM es dueño de la visita, no del cliente, ni de la red, ni del dinero.** Sabe que Jorge instaló la ONT `EJMP0001A2B3` en la casa 14 de la calle Los Sauces a las 9:50 y que midió −21,3 dBm. No sabe cuánto paga Elena por mes (eso es del CRM y de la facturación), no autoriza la ONT en la OLT (eso lo hace la activación del OSS) y no sabe cuánto costó el equipo (eso es del ERP).

Tres casos se confunden siempre, y conviene separarlos ya:

- **«Avisar al cliente que el técnico va en camino».** El FSM calcula la hora estimada de llegada, porque conoce la ruta; el CRM manda el mensaje, porque es dueño del canal con el cliente. El capítulo 16 lo arma completo.
- **«Activar la ONT».** El técnico la conecta y escanea el serial en su app; el FSM pasa el dato; la activación la hace el OSS hablando con la OLT. El capítulo 8 muestra cómo se ve desde la app.
- **«Pagarle al contratista».** El FSM sabe cuántas órdenes cerró cada cuadrilla y con qué calidad; el pago lo registra el ERP.

*Diagrama: **La reparación de Carmen, de sistema en sistema.** Cinco participantes: Carmen, el CRM, el sistema de tickets, el FSM y la app del técnico; el tiempo corre hacia abajo. En la atención (① y ②), Carmen llama porque su ONT tiene la luz roja, y el CRM abre un caso y, con él, un ticket técnico. En la agenda (③ a ⑤), el ticket pide una visita, el FSM ofrece las franjas libres a través del CRM y reserva la que Carmen elige. En la visita (⑥ y ⑦), la orden llega a la app del técnico, que la cierra con la causa (un latiguillo pisado), la potencia y las fotos. En el cierre (⑧ y ⑨), el FSM avisa al sistema de tickets, que resuelve el ticket, y el CRM se lo cuenta a Carmen. A la derecha, el dueño de cada fase: el FSM solo es dueño de las dos del medio.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-3))

Ahora pruébalo tú. Algunas tareas son obvias; otras, como el aviso de «va en camino» o el descuento de la ONT del stock, son justo las que se discuten en las reuniones.

> **Laboratorio interactivo: ¿Quién lo hace?**
>
> Quince tareas de un operador de fibra, cada una con cinco botones: CRM, OSS, FSM, NMS y tickets, ERP. Asigna cada tarea al sistema que es su dueño y aprieta «Revisar». Las que fallas muestran por qué eran de otro. Fíjate en cuántas son del FSM y en qué se parecen.
>
> Cada tarea tiene un solo dueño, aunque otros sistemas la consulten o participen.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-lab-1

## La fuerza de campo vista desde el OSS

El curso [OSS](https://aaramirez.github.io/oss/temario.html) dedica su capítulo 9, [«La fuerza de trabajo en campo»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html), a este mismo sistema, pero visto desde afuera: como un paso dentro de la orden de servicio. Ahí, el alta de Carmen (`OS-77120`) genera una orden de trabajo, el sistema de campo le ofrece una ventana de 9 a 12 el jueves, Jorge instala y, cuando cierra con el serial y la potencia, el gestor de órdenes recién entonces dispara la activación. Para el OSS, el FSM es una caja que recibe una tarea y devuelve datos.

El curso [Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/temario.html) hace lo mismo desde más lejos: en su [capítulo 7](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html), el FSM es una ficha del mapa del operador, dueño de las órdenes de trabajo, las citas y las evidencias de la visita, que habla con el gestor de órdenes, el sistema de tickets, el inventario, el ERP y el bus de eventos.

Este curso abre esa caja. Lo que en el OSS es una flecha («agendar la visita») aquí es un capítulo con tres laboratorios; lo que en la arquitectura es una línea («recibe las evidencias»), aquí es una app que funciona sin señal y un catálogo de códigos de cierre.

## Las personas

Un FSM lo usan siete papeles distintos, y cada uno ve una parte. En Fibra Ejemplo tienen nombre:

- **El cliente.** Elige su cita, abre la puerta y firma la conformidad. Ve una franja, un aviso de «va en camino» y, al final, una encuesta. En este curso aparecen Elena (casa 14 de la calle Los Sauces, la primera clienta del barrio) y Carmen (casa 214), entre otros.
- **El agente de atención.** Abre el caso y, si hace falta visita, la pide y le ofrece al cliente las franjas libres. Lucía atiende la cola de Fibra Ejemplo en Contacto Uno, el centro de contacto tercerizado. Ve el estado de la orden desde el CRM, no desde el FSM.
- **El despachador.** Ismael, en la central Norte. Asigna las órdenes, rehace el plan cuando entra una urgencia y vigila los atrasos. Es el usuario más intenso del sistema: lo tiene abierto todo el día.
- **El técnico.** Jorge, técnico propio que instala; Marta, de otra cuadrilla propia; Raúl, que solo hace reparaciones y retiros, y otros tres técnicos propios que aparecen en el día de ejemplo. Ven el FSM a través de la app: su lista del día, la ruta y la orden abierta.
- **El supervisor de campo.** Leonor supervisa a las cuadrillas de la zona Norte. Revisa el avance del día, aprueba excepciones (una orden que se cierra sin foto porque el cliente no lo permitió) y acompaña a los técnicos nuevos.
- **El contratista.** Cuadrillas del Valle, una empresa contratista con dos cuadrillas en Las Acacias, las de Hugo y Ramón. Ve solo las órdenes que le asignan, con los datos justos para hacerlas, y cobra por orden cerrada.
- **El auditor de calidad.** Revisa una muestra de las fotos y de las mediciones, sale a visitas de control y lleva el puntaje de cada técnico y de cada contratista. En Fibra Ejemplo esa coordinación también es de Leonor.

*Diagrama: **Siete papeles alrededor de una orden.** En el centro, una orden de trabajo de instalación. Alrededor, los siete papeles con su nombre en Fibra Ejemplo, la pantalla que usan y la acción principal que hacen sobre la orden: el cliente elige la cita y firma; la agente la pide desde el CRM; el despachador la asigna; el técnico la ejecuta en la app; la supervisora aprueba excepciones; el contratista la recibe filtrada; la auditoría de calidad, que también coordina Leonor, revisa una muestra. Los papeles de arriba tocan la orden antes de la visita; los de abajo, durante y después.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-4))

Que cada papel vea solo su parte no es un capricho: es una decisión de diseño. El contratista no necesita ver el plan del cliente ni su historia de pagos; el técnico no necesita ver las órdenes de los demás; el agente no necesita mover órdenes entre técnicos. Darle a cada uno lo justo protege los datos del cliente y evita errores. El capítulo 5 vuelve sobre lo que el contratista ve del sistema.

## Plataformas del mercado

Casi ningún operador escribe su FSM desde cero. Hay plataformas comerciales y abiertas que traen resueltos los ocho trabajos, en distinto grado. Estos son **ejemplos públicos del mercado**, no recomendaciones ni lo que usa ningún operador en particular:

| Plataforma | Tipo | Qué la distingue |
|---|---|---|
| Salesforce Field Service | Comercial, en la nube | Vive dentro del CRM de Salesforce: el caso y la orden de trabajo comparten base de datos |
| ServiceNow Field Service Management | Comercial, en la nube | Viene del mundo de los tickets y de la gestión de servicios de TI |
| Microsoft Dynamics 365 Field Service | Comercial, en la nube | Parte de la familia Dynamics, con su CRM y su ERP |
| Oracle Field Service | Comercial, en la nube | Conocida por su motor de agenda y de rutas |
| Odoo Field Service | Abierta (comunidad) y comercial | La versión de la OCA, de la práctica anterior, es código abierto y se instala por módulos |
| ERPNext | Abierta | Un ERP abierto con visitas de mantenimiento y órdenes de servicio |

Todas comparten el mismo esqueleto: órdenes con estados, recursos con habilidades, una agenda, una app móvil y conectores hacia otros sistemas. Cambian en cuánto trae cada una resuelto, en cómo se integra con lo que el operador ya tiene y en el precio, que suele cobrarse por técnico y por mes. El capítulo 17 vuelve sobre la decisión de construir o comprar, con lo que siempre hay que construir aunque se compre.

> **En la práctica.** Si trabajas en atención, la próxima vez que un cliente pregunte «¿a qué hora viene el técnico?», fíjate de dónde sale la respuesta de tu pantalla: es el FSM hablando a través del CRM. Si la franja que le ofreces desaparece mientras hablas, no es un error: otro agente o el propio cliente en la web tomó el último cupo. Si trabajas en finanzas, el costo de una instalación no termina en la ONT: incluye las horas de técnico, el traslado y, sobre todo, las visitas que hay que repetir. Y si trabajas en sistemas, la regla de la frontera ahorra discusiones: antes de agregar un campo al FSM, pregunta de quién es ese dato.

## Un día de Fibra Ejemplo en Las Acacias

Volvamos al martes de Ismael, el 10 de noviembre. Las Acacias es un barrio de 512 casas en 32 manzanas de 16 casas, atendido desde la central Norte, a unos tres kilómetros. Fibra Ejemplo lo tiene encendido desde hace unos meses y vende planes de 200 y 500 Mbps. Para el despacho, el barrio se parte en dos zonas: ACA-1, las manzanas 1 a 16, al norte, y ACA-2, las manzanas 17 a 32, al sur.

Ese martes trabajan en el barrio ocho técnicos. Seis son propios de Fibra Ejemplo: Jorge y Marta, que instalan y reparan; Raúl, que solo hace reparaciones y retiros; Camila, que hace de todo; Ernesto, que repara y además sabe empalmar, y Lorena, que instala. Los otros dos, Hugo y Ramón, son las dos cuadrillas de Cuadrillas del Valle. El turno de los propios va de 8:00 a 17:00, con una hora de almuerzo; el de los contratistas, de 7:00 a 16:00. Las citas se ofrecen en tres ventanas: de 8 a 11, de 11 a 14 y de 14 a 17.

El día tiene 31 órdenes:

- **Veinte instalaciones.** Clientes nuevos que contrataron la semana anterior y eligieron su ventana. Cada una toma, en promedio, una hora y media en la casa.
- **Ocho reparaciones.** Clientes que llamaron por una falla que no se pudo resolver a distancia. Unos 45 minutos en promedio.
- **Dos retiros.** Clientes que se dieron de baja y tienen que devolver la ONT. Veinte minutos cada uno.
- **Una avería.** El cable aéreo de la caja `NAP-ACA-27`, cortado a las 8:40, que dejó sin servicio a unos ocho clientes. No es una visita a una casa: es un empalme en la calle, frente a la caja, y lo hace la cuadrilla de planta externa de la central Norte, que no es de las ocho del barrio.

Entre una visita y la siguiente, dentro del barrio, el técnico tarda unos quince minutos en llegar, estacionar y bajar las herramientas.

*Diagrama: **El martes en horas.** Una barra con el trabajo de los ocho técnicos, a escala: las veinte instalaciones suman 30 horas en las casas; las ocho reparaciones, 6; los dos retiros, menos de una; y los traslados entre las 30 visitas, a quince minutos cada uno, 7 horas y media más. En total, unas 44 horas. La línea rosada es la capacidad: ocho técnicos por ocho horas son 64. Las 20 horas que sobran no se regalan: son la reserva para las reparaciones que entran durante el día, para las visitas que se alargan y para el mantenimiento preventivo, que llena los huecos (capítulo 4). Abajo, aparte, la avería: unas 3 horas de empalme de la cuadrilla de planta externa.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-5))

La avería es la que pone a prueba al sistema. El NMS ve caer a la vez todas las ONT de una caja, el sistema de tickets abre un ticket masivo y le pide al FSM **una sola** orden de trabajo, aunque llamen ocho clientes. Si cada llamada creara su propia orden, Ismael tendría ocho visitas a casas donde no hay nada que arreglar. Las llamadas de los clientes, como la que atendió Lucía, se cuelgan como hijas del ticket masivo y no generan visitas. A media mañana, el empalme termina, las ONT vuelven y el FSM avisa al ticket, que se resuelve y le avisa al CRM.

Mira el día entero, desde que se crean las órdenes hasta que se cierran.

> **Laboratorio interactivo: Un día en el mapa**
>
> El mapa de Las Acacias con las 31 órdenes del martes. Aprieta «Reproducir» o mueve el reloj entre las 7:00 y las 19:00, y mira cómo cada orden pasa de agendada a asignada, en camino, en sitio y completada. Detén el reloj y toca un punto para ver en qué estado está esa orden y quién la tiene. Fíjate en qué pasa a las 8:40 en la manzana 27, y en los técnicos que tienen más trabajo del que cabe en sus franjas: llegan tarde y alguno termina pasadas las 17:00.
>
> Toca un punto (o selecciónalo con Tab y Enter) para ver su orden. Los tiempos son los promedios de Fibra Ejemplo: 15 minutos de traslado, hora y media por instalación, 45 minutos por reparación y 20 por retiro, con una hora de almuerzo. Las órdenes y sus horas son las del martes 10 de noviembre en los datos del código de ejemplo del curso; algunas terminan después de las 17:00 porque la asignación manual le dio a alguien más visitas de las que cabían.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-lab-2

Al final del día, las 31 órdenes están completadas. Es un buen martes, y no siempre es así: en un mes normal, una de cada catorce instalaciones encuentra al cliente ausente y algunas reparaciones quedan esperando un repuesto. Leonor revisa en la tarde una muestra de las fotos de cierre. Las órdenes que no se completan a la primera, y lo que encuentra esa muestra, son justamente de lo que tratan los capítulos siguientes.

> **Un caso real.** Un operador FTTH de la región manejaba sus visitas con planillas y llamadas telefónicas: el despachador armaba el día en una hoja de cálculo, se lo dictaba por teléfono a cada técnico y anotaba los cierres cuando los técnicos volvían a llamar. Cuando una falla masiva entraba a media mañana, nadie sabía dónde estaba cada cuadrilla, y las llamadas de los clientes se convertían en visitas repetidas a casas que no tenían nada. Al implementar un FSM, lo primero que cambió no fue la productividad sino la información: por primera vez se supo a qué hora llegaba de verdad cada técnico y por qué se cerraba cada orden. Con eso se pudieron corregir la agenda y las rutas, y recién entonces subió el número de visitas por técnico.

La regla con la que trabaja Fibra Ejemplo, y con la que termina este capítulo, es la de la torre de control: **el FSM no es dueño del cliente ni de la red, sino de la visita.**

### Pruébate

- **¿Qué es una orden de trabajo y en qué se diferencia de una orden de servicio?**
  Respuesta: Una orden de trabajo es una visita: un técnico, un lugar, una hora y una tarea; vive en el FSM. Una orden de servicio es un cambio en los servicios del cliente (alta, cambio de plan, baja); vive en el OSS y puede generar o no una orden de trabajo.
- **Nombra los ocho trabajos de un FSM y di cuáles ocurren en la casa del cliente.**
  Respuesta: Órdenes de trabajo, agenda, despacho, rutas, app del técnico, materiales en campo, cierre y calidad. En la casa ocurren la app del técnico y los materiales; los demás pasan en la oficina o en el sistema.
- **¿Quién calcula y quién manda el aviso de «el técnico va en camino»?**
  Respuesta: El FSM calcula la hora estimada de llegada porque conoce la ruta; el CRM manda el mensaje porque es dueño del canal con el cliente.
- **Una ONT se instala en una casa. ¿Qué sistema la descuenta de la camioneta, cuál la activa en la red y cuál registra su costo?**
  Respuesta: El FSM la descuenta del stock de la camioneta; la activación del OSS la autoriza en la OLT; el ERP registra su costo.
- **¿Por qué una falla que deja sin servicio a ocho clientes de una misma caja debe generar una sola orden de trabajo?**
  Respuesta: Porque el trabajo es uno solo, en la calle (un empalme). Si cada llamada creara una orden, el FSM mandaría técnicos a ocho casas donde no hay nada que arreglar.
- **¿Por qué el contratista ve solo una parte de los datos de la orden?**
  Respuesta: Para proteger los datos del cliente y evitar errores: necesita la dirección, la tarea, la ventana y los materiales, no el plan, los pagos ni las órdenes de otros.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es una aplicación «en la nube» que se cobra por usuario y por mes, y qué cambia frente a instalar el sistema en servidores propios?
   Pista: busca «SaaS frente a instalación local».
2. ¿Qué hace la OCA y cómo se organiza una comunidad de código abierto alrededor de un producto comercial como Odoo?
   Pista: busca «Odoo Community Association».
3. ¿Qué mide un dBm y por qué la potencia que llega por la fibra es un número negativo?
   Pista: busca «dBm potencia óptica».
4. ¿Qué es un empalme por fusión y qué equipo usa la cuadrilla para hacerlo?
   Pista: busca «fusionadora de fibra óptica».
5. ¿Cómo sabe un sistema en qué orden deben ocurrir los pasos de un proceso que cruza varios sistemas?
   Pista: busca «orquestación y coreografía de servicios».

### Para saber más

- [La fuerza de trabajo en campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Vigilar, atender y reparar, capítulo 7 de Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html) · lectura
- [OSS, capítulo 36 de Cómo funciona un telco](https://aaramirez.github.io/telco/36-oss.html) · lectura
- [Field service: el FSM abierto de la OCA para Odoo (GitHub, inglés)](https://github.com/OCA/field-service) · código
- [Field service management (Wikipedia, inglés)](https://en.wikipedia.org/wiki/Field_service_management) · lectura

Lo que te llevas: **el FSM es dueño de la visita: quién, cuándo, con qué y cómo quedó; lo que pasa antes y después lo pide o lo entrega a otro sistema.**
