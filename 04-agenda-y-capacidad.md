---
titulo: "Agenda y capacidad: ventanas, cupos y citas que se cumplen"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 04 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Agenda y capacidad: ventanas, cupos y citas que se cumplen

*Cuando la página le ofrece al cliente «jueves de 8 a 11», le está haciendo una promesa. Este capítulo muestra de dónde salen esas franjas: cuántas visitas caben por zona, por habilidad y por día, cuánto se guarda para lo urgente, cómo elige el cliente su cita y qué pasa cuando no abre la puerta.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html.

Un domingo a las nueve de la noche, una vecina de la manzana 4 de Las Acacias contrata Hogar 500 desde su teléfono. La página le muestra las franjas libres para la instalación: el lunes no hay nada, el martes solo queda la de 14 a 17 y el miércoles están las tres. Elige el martes. Nadie le explica por qué el lunes estaba vacío, pero hay una razón concreta: el lunes, en la zona norte del barrio, solo instalan Jorge y la mitad del día de Ramón, porque Camila no trabaja los lunes, y sus horas ya estaban vendidas.

Esa pantalla con franjas es la cara visible de la **agenda** (*scheduling*) del FSM. Detrás hay una cuenta que se hace cada vez que alguien pide una cita: cuántas horas de técnico hay en esa zona, ese día y con esa habilidad, cuántas ya están tomadas y cuántas se guardan para lo que no se puede agendar. Si la cuenta está bien hecha, la franja que se ofrece es una promesa que se cumple. Si está mal, el técnico llega tarde, o no llega, y el cliente lo recuerda.

## El consultorio médico

> **Imagínalo así.** Piensa en un consultorio con tres médicos. La recepcionista no inventa los turnos: sabe que cada médico atiende de 8 a 13, que una consulta dura veinte minutos y que hay que dejar un hueco por la mañana para las urgencias. Con eso sabe cuántos turnos puede dar cada día. Si un médico se va de vacaciones, desaparecen sus turnos; si las consultas de control duran el doble, caben la mitad. Y si un paciente no viene, el turno se pierde, salvo que alguien llame el día antes para confirmar y se lo pueda dar a otro.

El FSM hace el trabajo de esa recepcionista. Cada franja que ofrece es un **cupo** (*slot* o *booking slot*): un lugar en la agenda de una zona, para una habilidad, en un día y una ventana. Los cupos no se inventan: salen de los turnos de los técnicos, de lo que dura cada tipo de orden y de cuánto se guarda para urgencias. La pantalla del cliente solo muestra los que todavía están libres.

## Ventanas de cita: cuánto se promete

La **ventana de cita** (*appointment window*) es el intervalo en que el técnico se compromete a llegar. Se promete una ventana y no una hora exacta porque el trabajo de campo tiene incertidumbre: la visita anterior puede alargarse, un conector puede estar sucio, el tránsito cambia. Lo que se elige es su ancho, y cada ancho tiene un costo distinto para cada lado.

- **La mañana o la tarde entera** (de 8 a 12 o de 13 a 17). Para el operador es lo más cómodo: casi cualquier atraso cabe. Para el cliente es lo peor: pierde media jornada esperando.
- **Tres horas** (de 8 a 11, de 11 a 14 o de 14 a 17). Es lo que usa Fibra Ejemplo, y es habitual en el mercado: el cliente organiza su día y al despacho le queda margen.
- **Dos horas o una.** Al cliente le encanta; al operador le cuesta. Con una hora de ventana, un atraso de veinte minutos en la primera visita del día rompe las promesas de las siguientes.

*Diagrama: **Lo que cuesta cada promesa.** Cuatro filas, una por ancho de ventana: mañana o tarde (4 horas), 3 horas, 2 horas y 1 hora. A la izquierda, lo que puede esperar el cliente como máximo. A la derecha, dos barras con el porcentaje de citas en que el técnico llega después de la ventana, para instalaciones de 90 minutos: la gris sin reserva y la azul con una reserva del 15 % del día. Con cuatro horas y reserva se incumple menos del 1 % de las citas; con una hora, el 3,5 % aun con reserva y más del 20 % sin ella. Los números salen del modelo del laboratorio siguiente.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-diagrama-1))

Fíjate en que la ventana angosta no es mala por sí misma. Hay clientes que la pagan, como una pyme que no puede cerrar su local toda la mañana, y operadores que la ofrecen solo para ciertas órdenes. Lo que no funciona es prometer ventanas de una hora con la misma agenda que se armó para ventanas de tres.

## Capacidad por zona, por habilidad y por día

La **capacidad** (*capacity*) es cuánto trabajo se puede hacer. En un FSM se mide en minutos de técnico, y se calcula de arriba abajo:

1. **El turno.** Los técnicos propios de Fibra Ejemplo trabajan de 8:00 a 17:00, nueve horas; las cuadrillas de Cuadrillas del Valle, de 7:00 a 16:00.
2. **Menos el almuerzo.** Una hora. Quedan 480 minutos.
3. **Menos la reserva.** Fibra Ejemplo guarda el 15 % del día para lo que no se puede agendar: reparaciones urgentes, visitas que se alargan. Quedan 408 minutos que sí se ofrecen.
4. **Dividido por lo que dura cada visita más el traslado.** Una instalación toma unos 90 minutos en la casa y 15 de traslado dentro del barrio: 105 minutos. Caben 3,9; es decir, 3 instalaciones por técnico y por día, con algo de holgura.

*Diagrama: **Del turno a los cupos de un técnico.** Una barra que se va achicando de arriba abajo: el turno de 540 minutos; menos 60 de almuerzo, 480; menos el 15 % de reserva, 408. Abajo, dos formas de llenar esos 408 minutos: con instalaciones de 90 minutos más 15 de traslado caben 3 (y sobran 93 minutos); con reparaciones de 45 más 15, caben 6. Las piezas de colores muestran cada visita y su traslado; la gris del final, lo que sobra.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-diagrama-2))

Hasta aquí la cuenta es de un técnico. La agenda la hace por **zona**, por **habilidad** y por **día**, porque cada cliente pide una cita en un lugar, para un tipo de trabajo, en una fecha. En Las Acacias hay dos zonas de despacho, ACA-1 al norte (manzanas 1 a 16) y ACA-2 al sur (17 a 32), y cada técnico tiene las suyas:

| Técnico | Empresa | Habilidades | Zona | Días |
|---|---|---|---|---|
| Jorge | Fibra Ejemplo | instalación, reparación, factibilidad | ACA-1 | lunes a viernes |
| Marta | Fibra Ejemplo | instalación, reparación | ACA-2 | lunes a viernes |
| Raúl | Fibra Ejemplo | reparación, retiro | las dos | lunes a viernes |
| Camila | Fibra Ejemplo | instalación, reparación, retiro | ACA-1 | martes a sábado |
| Ernesto | Fibra Ejemplo | reparación, planta externa | las dos | lunes a viernes |
| Lorena | Fibra Ejemplo | instalación, factibilidad | ACA-2 | martes a sábado |
| Hugo | Cuadrillas del Valle | instalación, reparación, retiro | ACA-2 | lunes a sábado |
| Ramón | Cuadrillas del Valle | instalación, planta externa | las dos | lunes a sábado |

Con esta tabla se entiende el lunes vacío de la vecina de la manzana 4. Para instalar en ACA-1 un lunes solo están Jorge y Ramón, y Ramón reparte su día entre las dos zonas. Son unos 600 minutos ofrecibles: seis instalaciones. El martes llega Camila y la capacidad casi se duplica.

Dos detalles de la cuenta que se olvidan seguido. El primero: **los cupos de dos habilidades no se suman.** Jorge puede instalar o reparar, pero sus 408 minutos son los mismos: si se llenan de instalaciones, ya no le quedan reparaciones. El segundo: **un técnico en dos zonas no está entero en ninguna.** Si Ramón figura con 408 minutos en ACA-1 y otros 408 en ACA-2, la agenda vende el doble de lo que existe.

Mueve los números y mira qué pasa.

> **Laboratorio interactivo: Llena la agenda**
>
> Mueve el número de técnicos de instalación, la duración de cada instalación, el ancho de la ventana y la reserva para urgencias. Mira cuántos cupos se ofrecen en cada franja de un día en Las Acacias, cuántas citas se incumplirían en promedio y cuántas reparaciones urgentes caben en la reserva sin mover a nadie.
>
> Turno de 8:00 a 17:00 con una hora de almuerzo (480 minutos), 15 minutos de traslado entre casas y reparaciones urgentes de 45 minutos más 15 de traslado. Las citas incumplidas salen de simular 3.000 días: cada instalación dura más o menos que el promedio (unos 35 minutos de variación), los traslados también varían y cada técnico recibe en promedio 0,6 urgencias por día que tiene que meter entre dos visitas. La ventana se promete alrededor de la hora en que la agenda planifica llegar; el técnico puede llegar antes dentro de la ventana, nunca antes de que empiece. Es un modelo para comparar, no un pronóstico.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-lab-1

### Práctica (en la terminal): Calcula los cupos de una semana

El código de ejemplo del curso trae un programa que hace la cuenta de esta sección para una semana entera de Las Acacias: lee los turnos y las habilidades de `datos/tecnicos.csv`, la duración media de cada tipo de orden y las órdenes ya pedidas, y te dice qué combinación de zona, habilidad y día se queda sin cupos primero. Hazlo en la carpeta `fsm-ejemplo` del capítulo 2, con el entorno virtual activado.

```
python -m cap04.cupos
python -m cap04.cupos --reserva 0.30
python -m cap04.cupos --crecimiento 2
```

1. Con el primer comando, mira la tabla de cupos libres: una fila por zona y habilidad, una columna por día de la semana del 16 de noviembre.
2. Busca los ceros que no son por falta de demanda sino de técnicos: la factibilidad en ACA-2 el lunes y en ACA-1 el sábado. Compara con la tabla de técnicos de esta sección.
3. Lee el final: qué combinaciones están más cerca de agotarse y con cuánta más demanda se agotarían.
4. El segundo comando sube la reserva al 30 %. Mira cuántos cupos se pierden en la instalación de ACA-1.
5. El tercero simula que la demanda se duplica, como después de una campaña de ventas. Mira qué se agota primero.

**Qué observar:** la instalación en ACA-1 es la primera en apretarse, y casi siempre el lunes: es la zona con menos instaladores y el día en que Camila no trabaja. No es un problema de demanda sino de turnos, y se arregla moviendo un turno, no contratando a nadie. Los ceros de la factibilidad son del mismo tipo: Jorge no trabaja los sábados y Lorena no trabaja los lunes, así que esas franjas no deben aparecer nunca en la página. Si regeneraste los datos con otra semilla, los números cambian, pero el patrón de turnos se mantiene.

## Cupos y reservas para urgencias y para clientes empresa

Si la agenda vendiera el cien por ciento de las horas, cualquier imprevisto rompería el día. Por eso todo FSM guarda una parte de la capacidad fuera de la venta. Hay dos clases de reserva, y conviene no confundirlas.

**La reserva para urgencias** es tiempo que no se le ofrece a nadie por adelantado. Sirve para la reparación que entra a media mañana con prioridad alta, para la avería masiva que necesita una cuadrilla o para la instalación que se alarga porque la caja estaba más lejos. En Fibra Ejemplo es el 15 % del día de cada técnico. Si a las 17 horas no se usó, no se pierde del todo: el despacho la llena durante el día con órdenes sin cita, como el mantenimiento preventivo o un retiro con ventana ancha.

**El cupo reservado para clientes empresa** es tiempo que sí se ofrece, pero solo a algunos. La Farmacia Las Acacias tiene un contrato que promete reparación en ocho horas, y el Colegio Los Álamos, en cuatro. Si esas promesas tuvieran que competir con las citas de los hogares, se romperían el día en que la agenda está llena. Por eso se guarda, por zona y por día, un cupo que solo pueden tomar las órdenes con ese nivel de servicio.

La reserva tiene un costo visible: son horas pagadas que la página no vende. Y tiene un beneficio que se ve menos: es el colchón que hace que las citas se cumplan. Una agenda sin reserva parece más eficiente en la planilla y es la que más promesas rompe, como mostró el laboratorio. El tamaño correcto de la reserva no se adivina: se calcula con cuántas órdenes urgentes entraron en las mismas semanas del año anterior, y se revisa cada mes.

## Autoagendamiento: el cliente elige su cita

El **autoagendamiento** (*self-scheduling*) es que el cliente elija su cita sin hablar con nadie: en la página web, en la app o en una conversación de WhatsApp. El canal es del CRM, que es el dueño de la conversación con el cliente (el curso [Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html) lo trata a fondo). La agenda es del FSM. Entre los dos hay un diálogo de dos pasos que la industria tiene estandarizado.

*Diagrama: **Una cita elegida por el cliente, paso a paso.** Cuatro participantes: el cliente, el canal (web o WhatsApp, del CRM), el FSM y el despacho. En la búsqueda (① a ③), el cliente pide una cita, el canal le pregunta al FSM qué franjas hay para su dirección, su tipo de orden y la semana, y el FSM responde solo con las que tienen cupo para esa zona y esa habilidad. En la reserva (④ a ⑥), el cliente elige el martes de 14 a 17, el canal la reserva y el FSM la confirma y descuenta el cupo. En la confirmación (⑦), el CRM le manda el mensaje al cliente. Más tarde (⑧), el despacho asigna la orden a un técnico concreto. A la derecha, las fases: buscar y reservar son dos pedidos distintos, y entre uno y otro alguien más puede tomar el cupo.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-diagrama-3))

El contrato que describe ese diálogo es la **TMF646** del TM Forum (*Appointment Management*, gestión de citas), que el curso [OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) usa en su práctica: una operación para buscar franjas (`searchTimeSlot`) y otra para reservar una (`appointment`). Que sean dos pasos tiene una consecuencia que todo agente conoce: la franja que el cliente vio libre puede no estarlo cuando la elige, porque otro cliente la tomó en el medio. Un buen FSM lo resuelve reservando la franja por unos minutos mientras el cliente decide, o avisando con claridad que ya no está y ofreciendo la siguiente.

Lo que el cliente nunca ve es la cuenta de la sección anterior. Ve que algunas franjas aparecen y otras no, y no sabe que una franja puede faltar por tres razones distintas: porque está llena, porque nadie con esa habilidad trabaja ese día en su zona o porque lo que queda es la reserva para urgencias. Pruébalo como cliente.

> **Laboratorio interactivo: Autoagendamiento**
>
> Eres un cliente de Las Acacias que pide una cita para la semana del 16 de noviembre. Elige tu zona y el tipo de trabajo, y mira qué franjas te ofrece el FSM. Toca una franja vacía para ver por qué desapareció, y una libre para reservarla y ver cómo baja el cupo. Cambia de tipo de trabajo o de zona y mira qué días aparecen y desaparecen.
>
> Los turnos, las zonas y las habilidades son los de los ocho técnicos de Las Acacias en `datos/tecnicos.csv`. Cada visita ocupa su duración media más 15 minutos de traslado: instalación 90, reparación 45, retiro 20 y factibilidad 30. Cada franja guarda el 15 % de su tiempo como reserva para urgencias. Quien cubre las dos zonas reparte su tiempo por mitades. Lo ya vendido de la semana es inventado para el laboratorio.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-lab-2

## Reprogramaciones, confirmación el día antes y citas fallidas

Una cita agendada no es una cita cumplida. Entre el día en que se agenda y el día de la visita pasan cosas: el cliente tiene un imprevisto, se olvida, se va de viaje. Cada una de esas cosas termina en uno de dos lugares. Si el cliente avisa antes, es una **reprogramación** (*rescheduling*): la orden vuelve a «agendada» con una cita nueva, y el cupo viejo queda libre para otro. Si no avisa, el técnico va y la visita termina en «fallida», con el motivo «cliente ausente», como la de la casa 234 del capítulo 3.

La diferencia de costo es enorme. Una reprogramación con un día de aviso no cuesta casi nada: el cupo se vuelve a ofrecer. Una visita fallida cuesta el traslado, el tiempo de espera en la puerta, el cupo que no se pudo usar y una segunda visita.

Por eso casi todos los operadores hacen una **confirmación el día antes** (*appointment confirmation*). La tarde anterior, el FSM le pide al CRM que le mande al cliente un mensaje: «Mañana entre 8 y 11 lo visita un técnico de Fibra Ejemplo. Responda 1 para confirmar o 2 para cambiar la cita». Los que responden 2 se reprograman en el momento. Los que no responden quedan marcados, y el despacho puede llamarlos por la mañana o ponerlos al final de la ruta. Y si hay clientes esperando un cupo, los que se liberan se les ofrecen: una **lista de espera** (*waitlist*) convierte las ausencias anunciadas en visitas.

*Diagrama: **La confirmación del día antes y la cita fallida.** Cinco participantes: el FSM, el CRM, el cliente, el técnico y el despacho; el tiempo corre hacia abajo. La víspera (① a ③), a las 18:00, el FSM pide el recordatorio, el CRM se lo manda al cliente y el cliente responde: si cambia la cita, el cupo vuelve a la agenda. El día de la visita (④ a ⑦), si el cliente no respondió y no está, el técnico llega, toca el timbre, espera diez minutos y llama; la app guarda la hora, la ubicación y una foto de la puerta, y la orden pasa a «fallida» con el motivo «cliente ausente». Después (⑧ y ⑨), el FSM avisa al CRM, que le ofrece al cliente otra cita, y el despacho rellena el hueco de la ruta con una orden sin cita. A la derecha, el costo de cada camino: casi nada si el cliente avisa la víspera, una visita entera si no.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-diagrama-4))

## «Cliente ausente»: cómo se prueba, qué se cobra y cómo se reagenda

El motivo «cliente ausente» es delicado, porque el cliente casi siempre dice que estuvo. «Nadie tocó el timbre», «estuve toda la mañana». Si el operador no puede probar que el técnico fue, la conversación termina en un reclamo, y a veces en un crédito para el cliente. Por eso la app no deja marcar «cliente ausente» con un botón y nada más. Pide tres pruebas:

- **La ubicación y la hora**, que el teléfono guarda al marcar «en sitio» y al marcar «fallida». Dicen que el técnico estuvo en la puerta, a qué hora y cuánto tiempo.
- **Una llamada al cliente** desde la app, que queda registrada con su hora y su duración, aunque nadie conteste.
- **Una foto de la puerta** o de la fachada, con la hora y la ubicación en sus datos.

Además, el técnico tiene que esperar un tiempo mínimo, que fija el operador. En Fibra Ejemplo son diez minutos. Así se evita la visita de treinta segundos que llega, toca una vez y se va. El capítulo 7 muestra cómo la app guarda todo eso aunque no haya señal.

**¿Se cobra?** Depende del operador y de lo que permita la regulación de cada país. Algunos cobran la segunda visita de una instalación cuando la primera falló por ausencia; otros no cobran nada y prefieren no pelear con un cliente nuevo. Lo que todos hacen es registrarlo: dos ausencias seguidas, en Fibra Ejemplo, cancelan la orden y la devuelven al CRM, que decide si vale la pena volver a contactar al cliente.

**¿Cómo se reagenda?** Con prioridad, pero sin saltarse a nadie: la nueva cita se ofrece en las primeras franjas libres, y el CRM se la propone al cliente en el mismo mensaje que le avisa que el técnico fue. En la casa 234, la visita fallida fue a las 8:31 y la nueva cita estaba agendada a las 9:32.

Simula una semana de Las Acacias y mira cuánto cuestan las ausencias, con y sin confirmación.

> **Laboratorio interactivo: Cliente ausente**
>
> Una semana de visitas en Las Acacias. Mueve la tasa de ausencia, activa o no la confirmación el día antes y la lista de espera, y ajusta el costo de una hora de técnico con su camioneta. Mira, día por día, cuántas visitas se completan, cuántas fallan por ausencia y cuántas se liberan a tiempo, y cuánto cuestan las fallidas en la semana y en el año.
>
> Una semana de lunes a sábado con 30 visitas por día en Las Acacias. Con la confirmación, 6 de cada 10 clientes que no van a estar lo avisan la víspera. Con la lista de espera, 8 de cada 10 cupos liberados se le ofrecen a otro cliente y se usan. Una visita fallida cuesta el traslado y los diez minutos de espera en la puerta (25 minutos de técnico) más el cupo perdido: la hora y media de trabajo que ya no se puede vender, menos lo que el despacho rellena con trabajo sin cita (la mitad). Un cupo liberado a tiempo sin lista de espera pierde solo esa mitad. Los costos son de ejemplo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-lab-3

## Pronosticar la demanda para planificar técnicos

Todo lo anterior supone que la cantidad de técnicos ya está decidida. Pero alguien tiene que decidirla, y con semanas o meses de anticipación, porque un técnico nuevo no se contrata ni se capacita de un día para otro. Para eso se hace un **pronóstico de demanda** (*demand forecast*): cuántas órdenes de cada tipo van a llegar por zona y por semana.

La demanda de campo tiene patrones que se repiten y que se pueden aprovechar:

- **Las instalaciones siguen a las ventas**, y las ventas siguen a las campañas comerciales. Si el área comercial planea una promoción en noviembre, la agenda de instalación de diciembre tiene que saberlo antes.
- **Las reparaciones siguen al clima y al calendario.** Las lluvias traen humedad a las cajas y los cortes de luz traen equipos que no vuelven a encender. Los lunes llegan los reclamos acumulados del fin de semana.
- **Los retiros siguen a las bajas**, que se pueden estimar con la tasa de bajas de cada mes.

Con el pronóstico se calcula cuántas horas de técnico hacen falta, y con las horas, cuántos técnicos, en qué zonas y con qué habilidades. Es la misma lógica de la sección de capacidad, al revés: en vez de preguntar cuántas visitas caben con los técnicos que hay, se pregunta cuántos técnicos hacen falta para las visitas que vienen. Los métodos de pronóstico, de los promedios móviles a los modelos que capturan tendencia y estacionalidad, están en el curso [Series de tiempo](https://aaramirez.github.io/mate-series-de-tiempo/temario.html); y la versión de este problema para los agentes de un centro de llamadas, con turnos y reductores, está en [Cómo funciona un call center](https://aaramirez.github.io/call-center/temario.html).

> **Un caso real.** Un operador FTTH de la región ofrecía en su página todas las franjas de la semana como si la capacidad fuera la misma todos los días. Los lunes, cuando llegaban los reclamos del fin de semana, las reparaciones urgentes desplazaban a las instalaciones agendadas, y los clientes nuevos recibían una llamada para mover su cita el mismo día. Al calcular los cupos por zona, por habilidad y por día con los turnos reales, y al guardar los lunes una reserva más grande para reparaciones, la página dejó de mostrar franjas que no se podían cumplir. Se vendieron menos citas los lunes y más los martes, y las reprogramaciones forzadas por el operador casi desaparecieron.

> **En la práctica.** Si trabajas en ventas o en atención, la próxima vez que una franja no aparezca, recuerda las tres razones: está llena, nadie con esa habilidad trabaja ese día en esa zona o es la reserva. Ofrecer «por favor, déjenme meterla igual» es pedirle al sistema que rompa una promesa. Si trabajas en despacho, mira cada mañana las citas sin confirmar: son las que tienen más probabilidad de terminar en «cliente ausente», y conviene llamarlas antes de que salga la camioneta. Y si trabajas en finanzas o en planificación, la reserva no es tiempo perdido: es lo que hace que las citas se cumplan, y su tamaño se discute con datos de urgencias, no con la planilla.

La idea con la que cierra este capítulo es la del consultorio: **la agenda ofrece solo los turnos que los médicos pueden atender, y guarda siempre un hueco para el que llega sin turno.**

### Pruébate

- **¿De qué tres cosas salen los cupos que el FSM le ofrece a un cliente?**
  Respuesta: De los turnos de los técnicos de esa zona con esa habilidad, de lo que dura cada tipo de orden (más el traslado) y de cuánto se guarda como reserva para urgencias.
- **Un técnico trabaja de 8 a 17 con una hora de almuerzo y una reserva del 15 %. ¿Cuántas reparaciones de 45 minutos más 15 de traslado puede tener agendadas?**
  Respuesta: 540 − 60 = 480 minutos; menos el 15 %, 408. Divididos por 60, son 6,8: seis reparaciones.
- **¿Por qué no se pueden sumar los cupos de instalación y de reparación de un mismo técnico?**
  Respuesta: Porque salen de los mismos minutos: si Jorge llena su día de instalaciones, ya no le queda tiempo para reparaciones.
- **¿Por qué el lunes no hay franjas de instalación en ACA-1 aunque el martes haya muchas?**
  Respuesta: Porque el lunes solo instalan ahí Jorge y la mitad del día de Ramón; Camila trabaja de martes a sábado. La capacidad del lunes es casi la mitad.
- **¿Qué diferencia hay entre una reprogramación y una visita fallida por cliente ausente, y cuál cuesta más?**
  Respuesta: En la reprogramación el cliente avisa antes y el cupo se vuelve a ofrecer. En la fallida el técnico va y no hay nadie: se pierden el traslado, la espera y el cupo, y hace falta otra visita. Cuesta mucho más la fallida.
- **¿Qué pruebas guarda la app antes de dejar marcar «cliente ausente»?**
  Respuesta: La hora y la ubicación al llegar y al marcar la falla, una llamada al cliente registrada y una foto de la puerta, además de un tiempo mínimo de espera.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la ley de Little y qué relación hay entre la cantidad de órdenes que esperan, las que llegan por día y el tiempo de espera?
   Pista: busca «ley de Little L = λW».
2. ¿Qué es el *overbooking* de las aerolíneas y por qué podría o no podría usarse en una agenda de técnicos?
   Pista: busca «overbooking gestión de ingresos aerolíneas».
3. ¿Qué es la distribución normal y por qué los atrasos que se acumulan a lo largo del día se parecen a ella?
   Pista: busca «teorema central del límite suma de tiempos».
4. ¿Qué dice la regulación de protección al consumidor de tu país sobre las visitas técnicas incumplidas por el operador?
   Pista: busca el reglamento de servicios de telecomunicaciones de tu regulador.
5. ¿Cómo funcionan los mensajes con botones de WhatsApp que usan las empresas para confirmar citas, y qué es una plantilla aprobada?
   Pista: busca «WhatsApp Business plantillas de mensajes».

### Para saber más

- [TMF646 Appointment Management: especificación en GitHub (TM Forum, inglés)](https://github.com/tmforum-apis/TMF646_AppointmentManagement) · norma
- [La fuerza de trabajo en campo, capítulo 9 del curso OSS: agendamiento y ventanas](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Previsión de la demanda (Wikipedia)](https://es.wikipedia.org/wiki/Previsi%C3%B3n_de_la_demanda) · lectura
- [Disponibilidad y calendario en el FSM de la OCA para Odoo (GitHub, inglés)](https://github.com/OCA/field-service/tree/18.0/fieldservice_availability) · código

Lo que te llevas: **una cita es una promesa: se ofrece solo la capacidad que existe, y se guarda un margen para lo que no se puede agendar.**
