---
titulo: "Integraciones: el FSM entre el CRM, el OSS, el NMS y el ERP"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 16 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Integraciones: el FSM entre el CRM, el OSS, el NMS y el ERP

*Ninguna orden de trabajo nace en el FSM y ninguna termina ahí: llega de un caso, de una orden de servicio o de una alarma, y su cierre le sirve al cliente, a la red y a la contabilidad. Este capítulo sigue esos mensajes de ida y vuelta, mira qué pasa cuando una avería masiva cambia el plan del día y explica cómo se calcula y se envía el «va en camino».*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html.

Domingo 1 de noviembre, 3:12 de la madrugada. La tarjeta 5 de la `OLT-NORTE-1`, la que lleva los ocho puertos de Las Acacias, deja de responder. Daniela, en el turno de noche del NOC, ve la alarma en segundos. A las 3:31 entra el primer reclamo de una casa del barrio y, hasta las 8:52, cuando la tarjeta de repuesto levanta, entran treinta. Ese domingo solo trabaja la guardia; las cuadrillas vuelven el lunes, y para el lunes el FSM de Fibra Ejemplo ya tiene dieciséis órdenes agendadas en Las Acacias.

¿Qué tiene que pasar con esas treinta reparaciones? Si cada reclamo se vuelve una visita, el lunes habrá técnicos tocando timbres de casas que funcionan desde las 8:52 del domingo. Y si la tarjeta hubiera caído un martes a media mañana, con Jorge en plena instalación, ¿quién le avisa que la ONT nueva no se va a poder activar? La respuesta no la tiene el FSM solo: la tiene la conversación entre el FSM y los sistemas que lo rodean. Este capítulo recorre esa conversación, sistema por sistema.

## La analogía de la central de taxis

> **Imagínalo así.** Piensa en una central de taxis de las de antes. Los pedidos le llegan por muchas ventanillas: el hotel llama, la clínica manda un mensaje, el aeropuerto tiene un mostrador propio. La central no es dueña de los huéspedes del hotel ni de los pacientes de la clínica: recibe un pedido con un nombre, una dirección y una hora, y decide qué auto va. Cuando el auto sale, avisa a la ventanilla que lo pidió, y es la ventanilla la que le dice a su cliente «su taxi llega en ocho minutos». Al final del día, la central le pasa a la administración los kilómetros, el combustible y lo que hay que pagarle a cada chofer. Si un día se corta una avenida, la central no espera a que cada pasajero se queje: avisa a todas las ventanillas que los viajes por esa zona se atrasan.

El FSM (*Field Service Management*, gestión del servicio en campo) es esa central. Las ventanillas son cuatro sistemas vecinos, cada uno con su propio curso:

- El **CRM** (*Customer Relationship Management*, gestión de la relación con el cliente), dueño del cliente, de sus casos y de los avisos que recibe.
- El **OSS** (*Operations Support Systems*, sistemas de soporte a la operación), dueño de la orden de servicio, del inventario de red y de la activación.
- El **NMS** (*Network Management System*, sistema de gestión de red), dueño de las alarmas, junto con el sistema de tickets que ordena la atención de las fallas.
- El **ERP** (*Enterprise Resource Planning*, planificación de recursos de la empresa), dueño de la contabilidad, las compras y el costo de los materiales.

El curso [Arquitectura de los sistemas de un telco, cap. 7](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html) dibuja la ficha del FSM dentro del mapa completo del operador. Aquí se mira el mismo mapa desde adentro de la central: qué entra, qué sale y qué hace el FSM con cada mensaje.

*Diagrama: **El FSM y sus cuatro ventanillas.** En el centro, el FSM con lo que es suyo: la orden de trabajo y la cita, la asignación y la ruta, las evidencias del cierre y el stock de cada camioneta. En las esquinas, los cuatro vecinos, cada uno con lo que **entra** al FSM desde él y lo que **sale** del FSM hacia él: el CRM manda el caso del cliente (a través del sistema de tickets) y recibe el estado de la visita y la hora estimada de llegada; el NMS y los tickets mandan el ticket de red y la avería masiva y reciben la suspensión y el cierre con su causa; el OSS manda la tarea de campo y recibe la serie, la potencia y el puerto usado; el ERP no pide visitas, solo recibe consumos, equipos recuperados y la liquidación. Las flechas continuas son pedidos que esperan respuesta; las discontinuas, avisos que el FSM publica en el bus de eventos. Abajo, la app del técnico, la única que habla con el FSM sin pasar por nadie.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-1))

Hay una regla que ordena todo el capítulo, y conviene decirla al principio: **el FSM no guarda copias de lo que no es suyo**. El nombre de Carmen, su plan o el puerto de la OLT donde está su ONT no son datos del FSM. Llegan con la orden, como una foto del momento, o se consultan cuando hacen falta. Lo que el FSM sí guarda, y nadie más, es la visita: quién fue, cuándo llegó, qué encontró, qué instaló y cómo quedó.

## Desde el CRM: el caso que se vuelve visita

Tres meses después de su instalación, la ONT de Carmen, en la casa 214, se pone en rojo. Ella escribe por WhatsApp y Lucía, en Contacto Uno, abre un **caso** (*case*) en el CRM: el registro de lo que la clienta pidió o reclamó, con su historia. Lucía hace las preguntas del guion, ve que no hay ninguna falla conocida en su zona y que la ONT no tiene luz. Eso no se arregla por teléfono.

En Fibra Ejemplo, el caso no crea la orden de trabajo directamente: pasa por el **sistema de tickets** (*trouble ticketing*), que es el dueño del problema técnico, con su SLA y su código de causa. El ticket pide la visita al FSM. En operadores más chicos, el CRM crea la orden directo; la idea es la misma, con un salto menos. Lo que importa es qué viaja en el pedido:

- **Quién y dónde**: el número de cliente (48214), el servicio afectado (`SRV-48214-01`) y la dirección con sus coordenadas (`DIR-ACA-14-214`).
- **Qué pasa**: el tipo de orden (reparación), el síntoma («ONT con luz roja») y lo que ya se probó.
- **Cuándo**: la ventana que eligió Carmen y la prioridad, que sale del SLA del ticket.
- **De dónde viene**: el número del ticket y el del caso, para que el aviso de vuelta encuentre su camino.

El FSM agenda, asigna a Raúl, el técnico de reparaciones, y, desde ese momento, **cada cambio de estado de la orden vuelve hacia atrás**: agendada, asignada, en camino, en sitio, completada. El sistema de tickets lo usa para su reloj del SLA; el CRM, para que Lucía o cualquier otro agente vea en la ficha de Carmen «técnico en sitio desde las 10:57» sin llamar a nadie. Cuando Raúl cierra con el código de causa «latiguillo dañado» y una foto del latiguillo nuevo, el ticket se resuelve, y el CRM escribe en la historia de la clienta qué pasó y cuándo. El caso, el aviso y la encuesta posterior son trabajo del CRM; el curso [CRM](https://aaramirez.github.io/sistemas-crm/temario.html) los cuenta a fondo.

*Diagrama: **La reparación de Carmen, de la conversación a la visita y de vuelta.** Cinco participantes: Carmen, el CRM con Lucía, el sistema de tickets, el FSM y la app de Raúl; el tiempo corre hacia abajo. En «abrir» (① a ③), Carmen escribe, Lucía abre el caso y el caso abre un ticket. En «pedir» (④ y ⑤), el ticket pide la visita con el cliente, el servicio, el síntoma y la prioridad, y el FSM contesta con el número de orden y la ventana. En «visitar» (⑥ a ⑧), la orden llega a la app de Jorge, que avisa en camino y en sitio. En «cerrar» (⑨ a ⑪), Jorge cierra con causa y foto, el FSM avisa al ticket y el ticket resuelve y escribe en el CRM. Las flechas continuas son pedidos que esperan respuesta; las discontinuas, avisos que viajan por el bus.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-2))

Fíjate en las flechas discontinuas del diagrama: casi todo lo que vuelve es un **evento** (*event*), un aviso de algo que ya pasó, que el FSM publica una vez y que lee quien lo necesite. El FSM no llama al CRM para contarle que Raúl llegó: publica «la orden pasó a en sitio» y sigue con lo suyo. Si mañana otro sistema quiere saberlo, se suscribe, y el FSM no cambia nada.

## Desde el OSS: la tarea de campo dentro de la orden de servicio

La instalación de Carmen empezó en otro lado. Cuando ella contrató, el pedido comercial `PC-48213` se volvió en el OSS la orden de servicio `OS-77120`, y el gestor de órdenes, al descomponerla, encontró que la casa 214 no tenía acometida. Esa regla del catálogo produjo una **tarea de campo**: una orden de trabajo hija de la orden de servicio. El curso [OSS, cap. 9 «Fuerza de campo»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) cuenta esa decisión y las dos APIs públicas del TM Forum que usa este tramo: la **TMF646** para buscar y reservar la cita y la **TMF697** para crear la orden de trabajo.

Lo que llega al FSM es distinto de lo que llega desde un caso. Además del cliente, la dirección y la ventana, el OSS manda los **datos técnicos reservados**: la caja `NAP-ACA-14` y su puerto 6, el puerto `0/5/3` de la `OLT-NORTE-1` y el modelo de ONT que corresponde al plan. El FSM no los decide ni los cambia: los muestra en la app de Jorge, que los necesita para saber a qué caja subir.

Y lo que vuelve también es distinto. La orden de servicio está **detenida esperando a la visita**: el gestor de órdenes no puede activar el servicio hasta que la orden de trabajo vuelva completada, porque necesita lo que Jorge registró en la casa. Por eso el cierre de una instalación no es un aviso más: es el mensaje que destraba la orden de servicio. Trae tres datos que el OSS no tiene de otra manera:

1. **La serie de la ONT instalada**, escaneada y no escrita a mano: `EJMP0002D214`. Con ella, el orquestador autoriza la ONT en la OLT.
2. **La potencia medida en la roseta**: −21,4 dBm, dentro del rango de la ONT (−8 a −27 dBm) y mejor que el umbral de aceptación de Fibra Ejemplo, −24 dBm.
3. **Lo que se usó de la planta**: el puerto de la caja, que pasa de reservado a ocupado.

El cuidado está en el primer dato. En la casa 231, otra cuadrilla cerró con la serie `EJMP0002E351` cuando la ONT colgada en la pared era la `EJMP0002E531`: dos dígitos invertidos. El OSS intentó autorizar una ONT que no estaba ahí, la orden cayó a la bandeja de excepciones y el inventario quedó con dos mentiras. Ese caso, que OSS cuenta desde su lado, es un problema de integración antes que de digitación: el FSM aceptó un dato que podía validar. El capítulo [«Medir y activar desde campo»](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html) muestra cómo la app compara la serie con lo que ve la OLT antes de dejar cerrar.

Una orden de servicio puede producir más de una orden de trabajo. Un traslado son dos visitas, una en la casa nueva y otra para retirar el equipo de la vieja; una baja es un retiro (como el de Carmen, `OS-91802`, cuando se da de baja). En todos los casos la relación es la misma: el OSS es el dueño del *qué* y del *para qué*; el FSM, del *quién*, el *cuándo* y el *cómo quedó*.

## Desde el NMS: la falla que pide visita y la avería masiva

El tercer origen de órdenes es la red misma. Cuando el NMS detecta algo que no se arregla a distancia, como una caja de manzana con humedad, un cable cortado o una tarjeta muerta, el sistema de tickets abre un ticket de red y le pide al FSM una orden: esta vez sin cliente que llamó, con una dirección que es un poste, una caja o una central, y con una habilidad distinta, porque empalmar un cable troncal no es instalar una ONT. El curso [NMS](https://aaramirez.github.io/nms/temario.html) explica cómo se detecta y se correlaciona la falla; aquí importa lo que llega al FSM.

Pero la integración más valiosa con el NMS no es la que crea órdenes: es la que **cambia las que ya existen**. Volvamos al domingo. A las 3:12, la `OLT-NORTE-1` avisa que la tarjeta 5 no responde. El NMS correlaciona cientos de avisos de ONT en una sola alarma, la gestión de servicio calcula el impacto (unos 410 servicios de Las Acacias) y el sistema de tickets abre el ticket padre, el problema `PS-3108`. Ese ticket le avisa al FSM con un evento: **avería masiva abierta, zona Las Acacias, tarjeta 5 de la `OLT-NORTE-1`**.

Con ese aviso, el FSM hace tres cosas:

- **Crea una orden urgente** para cambiar la tarjeta en la central Norte, con la habilidad de planta interna, y la asigna a la guardia.
- **Agrupa lo que llega después**. Cuando entra una reparación de una casa que cuelga de la tarjeta 5, el FSM no la agenda: la vincula al ticket padre, y el CRM le dice al cliente que hay una avería en su zona y cuándo se espera resolverla. Los treinta reclamos de la madrugada quedan colgando del problema, no de treinta visitas.
- **Suspende lo que está en curso**. Un domingo de madrugada no hay nada en la calle, pero si la tarjeta hubiera caído un martes a las diez, las órdenes del barrio que dependen de la red pasarían a suspendidas con el motivo «avería masiva `PS-3108`»: no tiene sentido mandar a Raúl a revisar una ONT sin luz cuando toda la tarjeta está caída, ni que Jorge instale una ONT que no se podría activar. Cada suspensión sale como evento, y el CRM avisa a esos clientes que su visita se mueve.

A las 8:52 la tarjeta nueva levanta, el NMS despeja la alarma y el ticket padre se resuelve. Otro evento vuelve al FSM: **avería masiva resuelta**. Ahora las reparaciones vinculadas se revisan una por una: el FSM le pregunta al gestor de OLT si la ONT de cada casa volvió a estar en línea. Si volvió, la orden se cancela con el código `CANCELADA_AVERIA_MASIVA`, que no cuenta como visita ni como reincidencia (el capítulo [«Reincidencias»](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html) explica por qué esa exclusión importa), y el CRM le confirma al cliente. Si sigue sin luz, la falla era otra y la orden se agenda como cualquier reparación. Las suspendidas, si las hubo, se reagendan con prioridad.

Los datos del curso cuentan cómo fue ese domingo en Fibra Ejemplo, que todavía no tenía esta integración: las treinta reparaciones se agendaron para el lunes, ocho se cancelaron a tiempo y veintidós se visitaron, para encontrar casas que ya navegaban. Veintidós visitas son casi un día entero de tres técnicos.

*Diagrama: **La avería masiva del domingo, mensaje por mensaje.** Seis participantes: la `OLT-NORTE-1`, el NMS, el sistema de tickets, el FSM, el CRM y la app de la guardia. En «detectar» (① y ②), la OLT avisa y el NMS correlaciona en una alarma. En «abrir» (③ y ④), el ticket padre `PS-3108` avisa al FSM y el FSM manda a la guardia a la central. En «agrupar» (⑤ a ⑦), desde las 3:31 cada reparación nueva del barrio se vincula al padre en lugar de agendarse, y el CRM avisa a cada cliente. En «volver» (⑧ a ⑩), la tarjeta levanta a las 8:52, el ticket se resuelve y el FSM cancela las reparaciones de las casas cuya ONT volvió. A la derecha, cuándo pasa cada fase: de las 3:12 a las 8:52, 340 minutos.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-3))

Pruébalo. El laboratorio reproduce la mañana del domingo con la integración prendida y apagada.

> **Laboratorio interactivo: Sigue la orden entre sistemas**
>
> Avanza paso a paso por el domingo y el lunes, y mira qué mensaje viaja a cada sistema y qué ve el cliente en cada momento. Después apaga la integración entre el NMS y el FSM y repite: cuenta cuántas visitas salen a casas que no tenían nada que arreglar.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-lab-1

La avería masiva también le enseña algo al despachador. Ismael, el despachador de la central Norte, llega el lunes a las 7:30 y encuentra el tablero limpio: las dieciséis órdenes del lunes, la orden urgente del domingo cerrada y ninguna reparación de la avería. Sin la integración, encuentra treinta reparaciones nuevas para el lunes y tiene que descubrir, una por una, cuáles eran de la tarjeta 5.

## Hacia el ERP: materiales, equipos recuperados y liquidación

El cuarto vecino no manda órdenes: **recibe las consecuencias económicas de cada visita**. El FSM sabe qué se usó en cada orden; el ERP sabe cuánto cuesta y en qué cuenta contable va. Son tres corrientes de datos:

- **Consumos de materiales.** Cuando Jorge cierra la instalación de Carmen, el FSM registra la ONT `EJMP0002D214` que salió de su camioneta, unos 40 metros de cable de acometida, dos conectores y una roseta. El FSM descuenta su propio stock de la camioneta (el capítulo [«El inventario en campo»](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html) lo trata a fondo) y le pasa al ERP el movimiento: qué salió, de qué bodega móvil y para qué orden. El ERP lo valoriza al costo y lo imputa: una instalación nueva es inversión; una reparación, gasto de mantenimiento.
- **Equipos recuperados.** El retiro de una ONT vieja o la tarjeta dañada del domingo vuelven a la bodega con su serie y su estado («funciona», «a revisar», «dañada»). El FSM avisa al ERP, que la reincorpora al stock o abre el reclamo al fabricante; el capítulo [«Garantías y RMA»](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html) sigue ese viaje.
- **Liquidación de contratistas.** Cuadrillas del Valle cobra por baremo: un precio por tipo de orden completada, con bonos y descuentos por calidad y reincidencia. El FSM tiene las órdenes con sus códigos de cierre; el ERP paga. A fin de mes, el FSM entrega la lista de órdenes liquidables por contratista y el ERP genera la factura a pagar.

Fíjate en que las tres corrientes tienen ritmos distintos. Un consumo conviene mandarlo enseguida, como evento, porque el stock de la camioneta y el de la bodega tienen que coincidir durante el día. La liquidación, en cambio, se cierra una vez por mes, y suele viajar en un **proceso por lotes** (*batch*): un archivo o una consulta que se procesa de una vez, después de que calidad revisó las órdenes del mes. El capítulo [«De la reincidencia a la causa raíz»](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html) muestra cómo se arma ese pago. El asiento contable, las compras de reposición y el costeo son del curso [ERP](https://aaramirez.github.io/sistemas-erp/temario.html).

## «El técnico va en camino»: el FSM calcula, el CRM avisa

Es la integración que más ve el cliente y la que más llamadas ahorra. La clienta de la casa 330 tiene una instalación con ventana de 14:00 a 17:00. A las 15:40 todavía no llegó nadie y no sabe si salir a buscar a sus hijos al colegio. Si llama a Contacto Uno a preguntar «¿dónde está el técnico?», esa llamada le cuesta al operador unos minutos de agente y no arregla nada.

La solución es un aviso proactivo, y su diseño reparte bien el trabajo:

1. **El FSM calcula la hora estimada de llegada**, la **ETA** (*Estimated Time of Arrival*). Sabe dónde está el técnico (el **GPS**, *Global Positioning System*, sistema de posicionamiento global, de su teléfono), qué orden tiene antes, cuánto le falta para terminarla y cuánto tarda el viaje según la matriz de tiempos de la ruta (el capítulo [«Rutas»](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html) cuenta cómo se calcula). Nadie más tiene esos datos.
2. **El FSM publica un evento** cuando la ETA cambia de manera que importa: cuando el técnico sale hacia la casa, cuando la llegada se mueve más de cierto margen o cuando ya no va a llegar dentro de la ventana.
3. **El CRM decide cómo y si avisar**: por qué canal (SMS, WhatsApp, la app), con qué plantilla, si el cliente aceptó recibir mensajes y si ya le mandó otro hace cinco minutos. El CRM es el dueño del canal y del consentimiento, y es el que guarda en la historia del cliente qué se le dijo.

Así, cuando Jorge cierra la visita anterior a las 15:45 y sale hacia la casa 330, el FSM publica «en camino, ETA 16:05» y la clienta recibe un WhatsApp con el nombre de Jorge, su foto y un enlace para ver la camioneta acercarse. Si Jorge se encuentra un corte de calle y la ETA pasa a 16:25, el FSM vuelve a publicar y el CRM manda una corrección. Si la ETA cae fuera de la ventana, el aviso cambia de tono: «su técnico llegará después de las 17:00; responda 1 para mantener la visita o 2 para reagendar». Esa respuesta vuelve al CRM y del CRM al FSM, como un pedido de reprogramación.

*Diagrama: **El aviso «va en camino».** Cinco participantes: la app de Jorge, el FSM, el bus de eventos, el CRM y el teléfono de la clienta de la casa 330. En «salir» (① y ②), la app marca en camino con la posición y el FSM calcula la ETA con la ruta. En «avisar» (③ a ⑤), el FSM publica el evento con la ETA, el CRM lo lee, elige el canal y envía el mensaje. En «corregir» (⑥ a ⑧), un atraso de veinte minutos mueve la ETA, el FSM vuelve a publicar porque superó el margen y la clienta recibe la corrección. En «llegar» (⑨), la app marca en sitio y el CRM deja de avisar. El FSM no conoce el canal ni la plantilla; el CRM no calcula la ruta.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-4))

La regla de cuándo avisar es una decisión de negocio con números detrás. Avisar demasiado pronto, cuando el técnico todavía tiene dos visitas por delante, da una hora que casi seguro va a cambiar. Avisar solo al salir deja al cliente sin información las primeras horas de la ventana. Volver a avisar por cada minuto de diferencia satura al cliente. Mueve la regla y mira cuántas llamadas de «¿dónde está el técnico?» llegan al call center.

> **Laboratorio interactivo: El aviso a tiempo**
>
> Mueve el atraso típico de los técnicos, el margen para volver a avisar y la regla de aviso, y mira en la línea de tiempo cuándo recibe cada cliente su mensaje. Abajo, cuántos clientes llaman a preguntar y cuántos mensajes se mandan en un día de veintiocho visitas.
>
> Modelo simplificado de un día con 28 visitas en tres ventanas de tres horas. Los porcentajes de clientes que llaman son de ejemplo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-lab-2

## Identificadores comunes, eventos y qué pasa cuando un sistema no responde

Todo lo anterior funciona por un detalle que no se ve: **cada sistema sabe de qué está hablando el otro**. Cuando el FSM publica «la orden pasó a en sitio», el CRM tiene que saber a qué cliente y a qué caso pertenece; cuando cierra una instalación, el OSS tiene que encontrar su orden de servicio. Eso se logra con **identificadores comunes**: cada dato lo numera su dueño, y los demás guardan ese número tal cual, sin inventar el suyo.

| Identificador | Ejemplo | Lo numera | Para qué lo usa el FSM |
|---|---|---|---|
| Cliente | `48214` | CRM | Para que el estado vuelva a la ficha de Carmen |
| Servicio | `SRV-48214-01` | OSS (inventario) | Para saber qué servicio afecta la visita y si cuelga de una avería |
| Dirección | `DIR-ACA-14-214` | OSS (GIS) | Para ubicar la casa y su caja en el mapa |
| Orden de servicio | `OS-77120` | OSS (gestor de órdenes) | Para que el cierre destrabe la orden correcta |
| Ticket o problema | `PS-3108` | Sistema de tickets | Para agrupar y suspender, y para avisar al cerrar |
| Orden de trabajo | `OT-30165` | FSM | El número propio de la visita, que los demás guardan |
| Serie del equipo | `EJMP0002D214` | Fabricante (y el inventario) | Para que el OSS active la ONT que de verdad se instaló |

En los datos del curso, la reparación de la luz roja de Carmen es la orden de trabajo `OT-30165`, del 21 de octubre. El número es del FSM; adentro, la orden guarda tal cual el del cliente, el del servicio y el del ticket, y no los renumera nunca.

Los avisos entre sistemas viajan por un **bus de eventos** (*event bus*), el sistema que recibe cada aviso y lo reparte a los que se suscribieron. En el mapa de Fibra Ejemplo, el gestor de órdenes publica `visita.solicitada` y el FSM contesta, al cerrar, con `visita.terminada`. En el código de ejemplo de este curso, cada aviso lleva un destino y un tipo: `cita_confirmada`, `tecnico_en_camino` y `orden_completada` para el CRM, `resultado_de_campo` para el OSS (el `visita.terminada` del mapa) y `consumo_de_materiales` para el ERP. El curso [Arquitectura de los sistemas de un telco, cap. 9](https://aaramirez.github.io/arquitectura-de-sistemas-telco/09-apis-eventos-y-buses.html) explica cuándo conviene una **API** (*Application Programming Interface*, interfaz de programación de aplicaciones), que pregunta y espera, y cuándo un evento, que avisa y sigue. Para el FSM la regla es sencilla: **se pregunta por API lo que el técnico necesita ya**, como los datos del cliente al abrir la orden o el resultado de activar la ONT, y **se avisa por evento lo que a otros les importa**, como cada cambio de estado.

Mira el contrato público de la orden de trabajo y busca en él estas mismas ideas.

### Práctica (en la terminal): Lee el contrato de una orden de trabajo (TMF697)

Vas a descargar la especificación pública de la API TMF697 *Work Order*, versión 4.0.0, del repositorio del TM Forum en GitHub, y listar sus estados, sus avisos y los campos que apuntan a otros sistemas. Necesitas Python 3 y nada más. Guarda este programa como `leer_tmf697.py`:

```
import json
import urllib.request

URL = ("https://raw.githubusercontent.com/tmforum-apis/TMF697_Work_Order/"
       "main/TMF697-WorkOrder-v4.0.0.swagger.json")

with urllib.request.urlopen(URL) as r:
    api = json.load(r)

defs = api["definitions"]
print("Estados de la orden de trabajo:")
print("  " + ", ".join(defs["WorkOrderStateType"]["enum"]))
print("Avisos que publica (rutas /listener/):")
for ruta in api["paths"]:
    if ruta.startswith("/listener/"):
        print("  " + ruta.replace("/listener/", ""))
print("Campos que apuntan a otros sistemas:")
for campo in ["externalId", "order", "relatedEntity", "relatedParty",
              "appointment", "place", "workOrderRelationship"]:
    p = defs["WorkOrder"]["properties"][campo]
    ref = p.get("$ref") or p.get("items", {}).get("$ref") or p.get("type")
    lista = " (lista)" if p.get("type") == "array" else ""
    print(f"  {campo:22} -> {ref.split('/')[-1]}{lista}")
```

```
# Windows
python leer_tmf697.py

# macOS y Linux
python3 leer_tmf697.py
```

1. Compara la lista de estados con los del capítulo [«El ciclo de vida de la orden»](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html): ¿cuál corresponde a «suspendida»?
2. Busca entre los avisos el que publicaría el FSM en cada cambio de estado.
3. Mira los campos del final y decide cuál guardaría el número `OS-77120` y cuál el ticket `PS-3108`.

**Qué observar:** la norma tiene once estados y uno de ellos es `held` (retenida), el que usa el FSM para la suspensión por avería masiva; `failed` y `cancelled` son estados distintos, como en el capítulo 3. El aviso `workOrderStateChangeEvent` es el «cambió de estado» que leen el CRM y el sistema de tickets. Y casi todo lo que apunta afuera es una **referencia** (`OrderRef`, `RelatedEntity`, `AppointmentRef`), no una copia: la orden de trabajo guarda el número de la orden de servicio, del ticket y de la cita, no sus datos. `externalId` es el número que le dio quien la pidió. Es la regla del capítulo escrita en un contrato.

Queda la pregunta incómoda: **¿qué pasa cuando un sistema no responde?** Pasa todos los días, y cada caso tiene su respuesta:

- **El CRM está caído.** Los eventos del FSM esperan en el bus. Cuando el CRM vuelve, lee lo pendiente en orden y la ficha de Carmen se pone al día. Ningún técnico se entera.
- **El FSM está caído.** El pedido de visita del OSS queda en el bus como un mensaje que nadie leyó, y se procesa al volver; el curso de Arquitectura lo muestra en la práctica del capítulo 13. Lo que no puede esperar es la app del técnico: por eso trabaja sin conexión, con todo lo del día guardado en el teléfono (el capítulo [«La app sin conexión»](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html) lo programa).
- **El ERP está caído.** Los consumos se acumulan y se mandan al volver. Durante ese rato, el stock contable va atrasado respecto del de la camioneta, y no pasa nada grave mientras nadie cierre el mes.
- **El gestor de OLT no contesta cuando Jorge activa la ONT.** Aquí sí hay alguien esperando. La app muestra el error, el FSM reintenta y, si no se resuelve en unos minutos, la orden queda completada en lo físico y la activación pasa a la bandeja de excepciones del OSS, con un dueño que no es Jorge.

Dos mecanismos hacen que nada se pierda ni se duplique en esos reintentos. El primero es la **bandeja de salida** (*outbox*, en inglés *transactional outbox*): el FSM guarda el cambio de estado y el aviso por enviar en la misma transacción de su base de datos, y un proceso aparte los publica, de modo que un aviso puede salir dos veces pero nunca cero. El segundo es la **idempotencia** (*idempotency*): cada aviso y cada pedido llevan un identificador fijo, y quien los recibe reconoce el repetido. Si el gestor de órdenes manda dos veces el mismo pedido de visita porque no recibió la respuesta, el FSM crea una sola orden. El curso de Arquitectura explica el porqué en su [capítulo 10](https://aaramirez.github.io/arquitectura-de-sistemas-telco/10-orquestacion-y-sagas.html); el capítulo siguiente, [«Construir el núcleo»](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html), los programa dentro del FSM.

*Diagrama: **Los identificadores que unen la visita con el resto.** En el centro, la orden de trabajo `OT-30165`, la luz roja de Carmen. A su alrededor, cada identificador con el color de su sistema dueño: el cliente `48214` y el caso (CRM), el ticket (sistema de tickets), el servicio `SRV-48214-01` y la dirección `DIR-ACA-14-214` (OSS) y la serie `EJMP0002D214` (fabricante e inventario). Abajo, un recuadro por cada sistema que no responde y lo que pasa con sus mensajes: los del CRM y el ERP esperan en el bus; si el FSM está caído, la app del técnico sigue sin conexión; y la activación que no responde va a la bandeja de excepciones.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-5))

> **Un caso real.** Un operador FTTH de la región tenía un FSM moderno y un CRM moderno, pero conectados por un proceso que cada noche copiaba las órdenes del día. Durante el día, los agentes no veían el estado de las visitas y, cuando un cliente preguntaba por su técnico, llamaban al despacho, que llamaba al técnico. Las llamadas de «¿dónde está el técnico?» eran una de las primeras causas de contacto. El arreglo tuvo dos partes: el FSM empezó a publicar cada cambio de estado como evento, y el aviso «va en camino» se armó en el CRM a partir de esos eventos, con una regla de corrección cuando la llegada se movía más de veinte minutos. Las llamadas por ese motivo bajaron a una fracción, y el despacho recuperó horas que gastaba de telefonista. La lección: el dato ya existía; lo que faltaba era que viajara a tiempo al sistema que habla con el cliente.

> **En la práctica.** Si atiendes clientes y uno pregunta por su técnico, la respuesta debería estar en la ficha, no en una llamada al despacho: si no lo está, el problema es de integración y vale la pena reportarlo. Si despachas, antes de mandar a alguien a una reparación mira si el servicio cuelga de una avería abierta. Si trabajas en finanzas y los consumos del FSM no cuadran con el stock contable, pregunta primero si alguna integración estuvo caída y cuándo se puso al día. Y si diseñas una integración nueva, haz las tres preguntas del capítulo: quién es el dueño del dato, si quien lo pide necesita la respuesta ya, y qué pasa con el mensaje si el otro lado no contesta.

Lo que te llevas: **el FSM no guarda copias de lo que no es suyo: recibe la orden con un identificador común, publica cada cambio de estado y deja que cada sistema actúe.** El CRM habla con el cliente, el OSS activa la red, el NMS y los tickets avisan de las averías y el ERP pone el precio; el FSM es el dueño de la visita y de lo que se aprendió en ella.

### Pruébate

- **¿Por qué el FSM no le manda el mensaje «va en camino» directamente al cliente?**
  Respuesta: Porque el canal, la plantilla y el consentimiento del cliente son del CRM, que además guarda en la historia qué se le dijo. El FSM calcula la ETA, que solo él puede calcular, y publica el evento; el CRM decide cómo y si avisar.
- **¿Qué tres datos del cierre de una instalación necesita el OSS para seguir con la orden de servicio?**
  Respuesta: La serie de la ONT instalada, la potencia medida en la roseta y el puerto de la caja que quedó ocupado.
- **Durante la caída de la tarjeta 5, entra una reparación nueva de una casa del puerto `0/5/3`. ¿Qué hace el FSM?**
  Respuesta: No la agenda: la vincula al ticket padre `PS-3108` y la deja suspendida hasta que la avería se resuelva, porque mandar una visita no arreglaría nada.
- **¿Por qué una reparación cancelada como «resuelta por avería masiva» no debe contar como reincidencia?**
  Respuesta: Porque la falla no fue de la casa ni del técnico, sino de la red; contarla ensuciaría el indicador y castigaría a quien no tuvo nada que ver.
- **El CRM estuvo caído una hora. ¿Se perdieron los cambios de estado de las órdenes de esa hora?**
  Respuesta: No. Los eventos esperaron en el bus y el CRM los leyó al volver, en orden.
- **¿Por qué la liquidación de un contratista puede viajar en un lote mensual y el consumo de materiales no?**
  Respuesta: Porque la liquidación se cierra una vez por mes, después de la revisión de calidad, mientras que el stock de la camioneta y el de la bodega tienen que coincidir durante el día.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un *webhook* y en qué se diferencia de suscribirse a un tema en un bus de eventos?
   Pista: busca «webhook vs message broker».
2. ¿Cómo se calcula la posición de un teléfono cuando no hay señal de GPS, por ejemplo dentro de un edificio?
   Pista: busca «A-GPS» y «posicionamiento por Wi-Fi».
3. ¿Qué reglas pone WhatsApp Business a los mensajes que una empresa envía sin que el cliente haya escrito antes?
   Pista: busca «WhatsApp Business plantillas de mensaje fuera de la ventana de 24 horas».
4. ¿Qué es la consistencia eventual y qué problemas trae mostrarle al cliente un estado que todavía no llegó a todos los sistemas?
   Pista: busca «eventual consistency».
5. ¿Qué diferencia hay entre una orden de trabajo y una cita en los modelos del TM Forum, y por qué son dos APIs distintas?
   Pista: compara TMF646 y TMF697.

### Para saber más

- [Fuerza de campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Vigilar, atender y reparar, capítulo 7 de Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html) · lectura
- [APIs, eventos y buses, capítulo 9 de Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/09-apis-eventos-y-buses.html) · lectura
- [Especificación TMF697 Work Order en GitHub (inglés)](https://github.com/tmforum-apis/TMF697_Work_Order) · norma
- [Especificación TMF646 Appointment en GitHub (inglés)](https://github.com/tmforum-apis/TMF646_AppointmentManagement) · norma
