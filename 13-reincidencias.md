---
titulo: "Reincidencias: cuando hay que volver a la misma casa"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 13 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Reincidencias: cuando hay que volver a la misma casa

*Una orden cerrada que vuelve a abrirse a la semana cuesta dos visitas y un cliente molesto. Este capítulo define qué cuenta como reincidencia, muestra cómo la ventana, el criterio, la atribución y las exclusiones cambian el número y el ranking, y por qué la caída de una tarjeta en la central puede culpar a un técnico que no hizo nada mal.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html.

Es el último día de noviembre en la central Norte de Fibra Ejemplo. Leonor, la supervisora de campo, abre el tablero con la reincidencia a 30 días de las reparaciones de octubre y ve una cifra en rojo: el 41 % de las reparaciones de Las Acacias «volvió». Debajo, el ranking de técnicos pone a Raúl en el segundo peor puesto: 14 de sus 32 reparaciones tuvieron otra en la misma casa antes de los 30 días.

Leonor no llama a Raúl todavía. Primero mira las órdenes que volvieron. Trece de las catorce se abrieron el mismo día, el domingo 1 de noviembre de madrugada, entre las 3:12 y las 8:52, cuando se cayó la tarjeta 5 de la `OLT-NORTE-1`, la **OLT** (*Optical Line Terminal*, terminal de línea óptica) de la central que da servicio al barrio, y Las Acacias se quedó sin servicio. Raúl había dejado esas casas funcionando a fines de octubre; lo que falló después fue la central. El número decía «Raúl trabaja mal» y la verdad era «la cuenta no excluye las averías masivas».

Este capítulo trata de esa cuenta. La **reincidencia** es el indicador que mide si el trabajo en campo aguanta, y por eso es el que más se usa para pagar, capacitar y corregir. Pero no es un número que el sistema «trae»: es una definición que alguien escribe. Cambia la ventana, el criterio o las exclusiones, y cambian la tasa y el ranking. Aquí verás cada una de esas piezas y cómo se calcula, con los datos del **FSM** (*Field Service Management*, gestión del servicio en campo), el número de Leonor.

> **Imagínalo así.** Llevas el auto al taller porque hace un ruido al frenar. El mecánico cambia las pastillas, te cobra y te lo devuelve. A los cinco días, el mismo ruido. Vuelves, y la pregunta que importa no es «¿cuántos autos arregló este taller?», sino «¿cuántos tuvo que volver a ver?». Ahora piensa en tres casos: vuelves a los cinco días por el mismo ruido; vuelves a los tres meses porque se te pinchó una llanta; vuelves a los diez días porque un árbol cayó sobre el capó. Solo el primero dice algo del trabajo del mecánico. Decidir cuál cuenta y cuál no es exactamente lo que hace una definición de reincidencia.

## Tres reincidencias distintas

En el trabajo de campo se usan tres medidas con el mismo apellido. Conviene separarlas desde el principio, porque responden preguntas distintas y castigan a personas distintas.

**Reincidencia de reparación** (*repeat repair*, reparación repetida). Una orden de reparación se cerró como resuelta y, poco después, la misma casa necesita otra reparación. Pregunta: **¿el arreglo aguantó?** Es la medida clásica del trabajo del técnico de reparaciones, como Raúl.

**Falla temprana de instalación** (*early life failure*, falla de vida temprana; en algunos operadores, *infant failure*). Una instalación se cerró como completa y, en los días siguientes, la casa necesita una reparación. Pregunta: **¿la instalación quedó bien hecha?** Mide el trabajo de quien instala, como Jorge o las cuadrillas de Cuadrillas del Valle. Una acometida mal grapada o un conector sucio funcionan el día de la visita y fallan a la semana, cuando el viento mueve el cable o la humedad entra en el conector. El curso «OSS» la llama reincidencia a secas en su capítulo de [fuerza de campo](https://aaramirez.github.io/oss/09-fuerza-de-campo.html): es la misma idea.

**Visitas repetidas** (*repeat visits*). Cualquier visita a la misma casa dentro de la ventana, sea del tipo que sea: una instalación seguida de un cambio de equipo, una reparación seguida de un retiro. Pregunta: **¿cuántas veces tuvimos que mandar a alguien a la misma puerta?** Mide el costo y la molestia para el cliente, no la calidad de una persona: sirve a finanzas y a quien diseña el proceso.

*Diagrama: **Tres reincidencias, tres preguntas.** Tres líneas de tiempo, una por medida, cada una con la orden de origen a la izquierda (un círculo lleno) y la orden que la hace reincidir a la derecha (un círculo con borde). Arriba, la reincidencia de reparación: una reparación de Raúl cerrada el día 0 y otra reparación el día 5 en la misma casa; pregunta «¿el arreglo aguantó?». En el medio, la falla temprana de instalación: la instalación de Jorge del día 0 y una reparación el día 9; pregunta «¿la instalación quedó bien?». Abajo, las visitas repetidas: una instalación el día 0 y un cambio de equipo el día 12; pregunta «¿cuántas veces fuimos?». La franja sombreada marca la ventana de 30 días; a la derecha, quién mira cada medida.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html#13-diagrama-1))

Las tres salen de la misma tabla: la historia de **órdenes de trabajo** (*work orders*) del FSM, con su casa, su tipo, su técnico, su cierre y sus **códigos de cierre y de causa**, que diseña el [capítulo 10](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html). Cambia qué orden se toma como origen y qué orden posterior se busca.

| Medida | Orden de origen | Orden que la hace reincidir | La mira |
|---|---|---|---|
| Reincidencia de reparación | Reparación cerrada como resuelta | Otra reparación (o garantía) en la misma casa | Supervisión de reparaciones, contratistas |
| Falla temprana de instalación | Instalación completa | Una reparación en la misma casa | Supervisión de instalaciones, contratistas |
| Visitas repetidas | Cualquier visita completada | Cualquier otra visita a la misma casa | Finanzas, procesos, experiencia del cliente |

Cada medida es una **tasa** (*rate*): de todas las órdenes de origen de un período, qué porcentaje tuvo una orden posterior que cumple la regla. Si Raúl cerró 40 reparaciones en un mes y 3 tuvieron otra reparación dentro de la ventana, su reincidencia es 3 ÷ 40 = 7,5 %.

## La ventana: 7, 15 o 30 días, contados desde el cierre

La **ventana** (*window*) es el plazo dentro del cual una orden posterior cuenta como reincidencia. Fuera de la ventana, la orden nueva es una falla nueva. Los valores más comunes son 7, 15 y 30 días, y cada uno mira una cosa distinta.

- **7 días** encuentra el arreglo que no sirvió: el conector que nunca quedó bien, la falla que el técnico no encontró. Es la más ligada a la persona, pero deja afuera las fallas lentas, como la humedad que tarda dos semanas en entrar en una caja mal cerrada.
- **30 días** encuentra también esas fallas lentas, pero empieza a mezclar fallas que no tienen nada que ver con la visita: un vecino que pisó el cable, un corte de energía, un equipo que se dañó solo. Mide más el estado de la casa y de la red que el trabajo del técnico.
- **15 días** es el término medio que muchos operadores eligen para pagar a contratistas: lo bastante largo para ver las fallas lentas, lo bastante corto para que la causa siga siendo probable.

**Desde el cierre, no desde la creación.** La ventana se cuenta desde que la orden de origen se cerró, porque es el momento en que el técnico dijo «quedó funcionando». Si se contara desde que el cliente reclamó, una reparación que tardó cuatro días en hacerse tendría cuatro días menos de ventana que otra que se hizo en el día. Y del lado de la orden nueva, se usa su **creación**, no su cierre: lo que importa es cuándo volvió a fallar, no cuánto tardamos en atenderla.

**La ventana necesita madurar.** Una reparación cerrada el 28 del mes todavía no tuvo 30 días para fallar cuando el mes termina. Si entra en la tasa del mes, cuenta como «no reincidió» aunque mañana pueda hacerlo, y la tasa sale más baja de lo que es. La regla es simple: **en la tasa de un período solo entran las órdenes cuya ventana ya terminó.** Por eso la reincidencia a 30 días de noviembre recién se puede publicar a fines de diciembre, y la de 7 días, a la semana. Es un precio que hay que conocer: cuanto más larga la ventana, más tarde llega la noticia.

*Diagrama: **La ventana se cuenta desde el cierre y tiene que madurar.** Una línea de tiempo de 45 días. La reparación de origen se crea el día 0 y se cierra el día 2: de ahí parten tres franjas, de 7, 15 y 30 días. Cuatro órdenes posteriores en la misma casa, marcadas por la fecha en que se crearon: el día 6 (entra en las tres ventanas), el día 13 (entra en 15 y 30), el día 25 (solo en 30) y el día 40 (en ninguna: es una falla nueva). Abajo, el fin del mes en el día 28: una reparación cerrada el día 26 todavía no completó ni su ventana de 7 días, y queda gris, fuera de la tasa del mes hasta que madure.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html#13-diagrama-2))

Hay un último detalle de la ventana: **una sola reincidencia por orden de origen**. Si después de la reparación de Raúl la casa tuvo dos reparaciones más en 30 días, la orden de Raúl reincidió una vez, no dos. La segunda reparación, a su vez, es origen de su propia cuenta: si tampoco aguantó, reincide ella, y se le atribuye a quien la hizo.

## Misma causa o cualquier causa

Ya sabes cuándo buscar la orden siguiente. Falta decidir **cuál** cuenta. Hay dos criterios.

**Cualquier causa** (*any cause*). Toda reparación en la misma casa dentro de la ventana cuenta, sin mirar qué tenía. Es fácil de calcular, porque no depende de los códigos, y difícil de discutir. Pero castiga al técnico por cosas que no hizo: si Raúl cambió un conector el lunes y el jueves la **ONT** (*Optical Network Terminal*, terminal de red óptica), el equipo donde termina la fibra en la casa, se quemó por una tormenta, la tasa de Raúl sube.

**Misma causa** (*same cause*). Solo cuenta si la orden nueva tiene la misma causa que la de origen, o una causa de la misma familia. Si Raúl arregló un conector sucio y el jueves vuelve a fallar el conector, cuenta; si lo que falló fue la ONT, no. Es mucho más justo con la persona, pero depende de que los códigos de causa estén bien puestos, y abre una puerta peligrosa: el técnico que vuelve a la casa puede elegir una causa distinta para que la visita no cuente. El [capítulo 14](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html) muestra cómo se detecta esa trampa.

En la práctica, los operadores usan un punto intermedio: **misma familia de causa**. El catálogo del capítulo 10 agrupa las causas en familias (de la red, del equipo, de la instalación, de la casa del cliente y sin falla encontrada), y la regla cuenta como reincidencia la orden nueva cuya causa está en la misma familia que la de origen, o la orden nueva con causa «de la instalación» después de cualquier visita, porque una falla de instalación siempre es responsabilidad de quien estuvo antes.

> **En la práctica.** Muchos tableros publican las dos tasas una al lado de la otra. Si la de cualquier causa es mucho más alta que la de misma causa, la casa tiene muchas fallas que no son del técnico: mira la red y el equipo. Si las dos son casi iguales, casi todas las vueltas son por lo mismo: mira el trabajo. Y si la de misma causa es casi cero en un contratista y alta en los demás, mira cómo cierra sus órdenes antes de felicitarlo.

## A quién se atribuye

Una reincidencia tiene al menos dos visitas: la que no aguantó y la que vino a arreglarla. La **atribución** (*attribution*) decide a cuál de las dos se le carga la reincidencia, y con ella, a qué técnico y a qué contratista.

**A la visita de origen.** Es la regla más común y la que tiene más sentido: si la casa volvió a fallar, el trabajo que no aguantó fue el primero. La reincidencia es de quien cerró la orden de origen. Se usa para evaluar técnicos y para descontar en el pago al contratista.

**Al último técnico.** Algunos tableros cargan la reincidencia a quien hizo la visita más reciente, porque «es el que tiene la casa ahora». Es un error frecuente: castiga al que vino a arreglar, que muchas veces es el técnico más experimentado, el que mandan cuando la primera visita falló. Sirve solo para una cosa: saber quién sabe qué está pasando en esa casa hoy.

**Al contratista o a la cuadrilla.** Cuando una orden la hizo una cuadrilla de dos personas, o cuando lo que se paga es el contrato y no la persona, la reincidencia se carga a la empresa: Cuadrillas del Valle, en el ejemplo. La tasa de la empresa no es el promedio de sus técnicos, sino la cuenta de todas sus órdenes de origen y todas sus reincidencias.

*Diagrama: **A quién se le carga la vuelta.** Una casa de Las Acacias con tres visitas en 20 días: el día 0 instala una cuadrilla de Cuadrillas del Valle; el día 6, Raúl repara un conector; el día 17, Marta vuelve por el mismo conector. Debajo, tres reglas de atribución, cada una con una flecha hacia quien se lleva la reincidencia. «A la visita de origen»: la falla del día 6 se le carga a la instalación del día 0 (falla temprana de la cuadrilla) y la del día 17, a la reparación de Raúl. «Al último técnico»: las dos se le cargan a Marta, que vino a arreglar. «Al contratista»: la falla temprana se suma a Cuadrillas del Valle, y la reparación de Raúl, a las cuadrillas propias. A la derecha, el texto de cada regla y por qué la del origen es la que se usa para evaluar.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html#13-diagrama-3))

Un caso más: **la cadena**. Una casa con cinco reparaciones en un mes no es cinco técnicos malos, sino una falla que nadie encontró, casi siempre de la red o de la casa. El FSM puede marcar esas casas como **reincidentes crónicas** (*chronic repeaters*) y mandarlas a una revisión distinta: un técnico senior, una medición en la caja de la manzana, una acometida nueva.

## Exclusiones: averías masivas, daño del cliente y órdenes que no se podían resolver en una visita

Volvamos a Leonor y a Raúl. La definición que dibujó su tablero era correcta en todo menos en una cosa: no tenía **exclusiones** (*exclusions*), la lista de órdenes que no cuentan como reincidencia aunque cumplan la ventana y el criterio. Hay tres familias.

### Averías masivas

Una **avería masiva** (*mass outage*) es una falla de la red que deja sin servicio a muchas casas a la vez: una tarjeta de la OLT, un cable de distribución cortado, un corte de energía en la central. El **NMS** (*Network Management System*, sistema de gestión de red) la detecta y el área de gestión de servicio abre un **problema** (*problem*), un registro que agrupa a todos los clientes afectados (lo cuentan a fondo los cursos [OSS](https://aaramirez.github.io/oss/10-gestion-de-servicio.html) y [NMS](https://aaramirez.github.io/nms/temario.html)).

Durante la avería, muchos clientes llaman y algunos terminan con una orden de reparación, sobre todo si la falla dura horas o si al volver la red su ONT se queda trabada. Esas órdenes caen dentro de la ventana de la última visita que tuvo cada casa. Sin exclusión, cada una es una reincidencia falsa para un técnico que no hizo nada mal.

El caso de Las Acacias es el de la caída de la tarjeta 5 de la `OLT-NORTE-1`: un domingo, de 3:12 a 8:52 (340 minutos), unos 205 clientes del barrio sin servicio, unos 410 servicios entre Internet y voz, el problema `PS-3108` y 41 llamadas. Esa madrugada entraron 30 órdenes de reparación, todas con el código de causa `RED-AVERIA-MASIVA` del catálogo del capítulo 10, y muchas cayeron justo en la ventana de las reparaciones que Raúl había hecho en las últimas semanas de octubre.

Hay dos formas de excluirlas, y conviene usar las dos:

1. **Por vínculo.** La orden nueva lleva el número del problema masivo (`PS-3108`) o la causa `RED-AVERIA-MASIVA`, porque el FSM la recibió agrupada desde el NMS o porque el agente la asoció al abrirla. Es la forma más limpia: se excluye toda orden vinculada a un problema masivo.
2. **Por tiempo y lugar.** Si la orden no tiene vínculo, se excluye la que se creó durante la avería, o hasta unas horas después de que terminó, en una casa que dependía del equipo caído. Para saber qué casas dependían de la tarjeta 5 hace falta el inventario de red del **OSS** (*Operations Support Systems*, sistemas de soporte de la operación): el FSM le pregunta, o guarda en cada orden el puerto **PON** (*Passive Optical Network*, red óptica pasiva) de la casa, el puerto de la OLT del que cuelga.

*Diagrama: **Cómo se excluye una avería masiva, paso a paso.** Cinco participantes: la `OLT-NORTE-1`, el NMS, la gestión de servicio del OSS, el FSM y el cálculo de reincidencia. ① A las 3:12 la tarjeta 5 cae y la OLT avisa al NMS. ② El NMS agrupa las alarmas y la gestión de servicio abre el problema `PS-3108` con la lista de casas afectadas. ③ Las órdenes de reparación que se crean el domingo llegan al FSM con el vínculo a `PS-3108`. ④ A las 8:52 la tarjeta vuelve y el problema se cierra con su hora de fin. ⑤ El cálculo de reincidencia descarta las órdenes vinculadas y las creadas en casas del puerto afectado entre las 3:12 y las 8:52 más un margen. A la derecha, cuántas reincidencias quedan en cada paso.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html#13-diagrama-4))

### Daño del cliente y causas ajenas

Hay fallas que vuelven por algo que hizo el cliente o un tercero: el latiguillo pisado bajo el sillón, el router propio que el cliente conectó y configuró mal, la mascota que mordió el cable, el pintor que arrancó la roseta. Si la orden nueva cierra con una causa de la familia «casa del cliente» (`CASA-LATIGUILLO-DANADO`, `CASA-SIN-ENERGIA`) y una foto que lo prueba, no es reincidencia del técnico anterior. La luz roja de Carmen a los tres meses, por el latiguillo pisado, no habría contado de todos modos, porque cayó fuera de la ventana; pero si hubiera pasado a los cinco días, tampoco debería contar.

Es la exclusión que más se presta a la trampa: si «daño del cliente» excluye, todos querrán cerrar con «daño del cliente». Por eso se exige la foto y se audita una muestra, como en el [capítulo 11](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html).

### Órdenes que no se podían resolver en una visita

Algunas visitas no terminan el trabajo, y no por culpa del técnico: falta un material que no estaba previsto, hay que pedir un permiso para entrar al poste, la falla está en la calle y necesita una cuadrilla de empalme. Si la primera visita cerró como **pendiente** o **derivada** con un código que lo dice, la segunda visita no es una reincidencia: es la continuación de la misma orden. Por eso el [capítulo 3](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html) distingue entre una orden con varias visitas y dos órdenes distintas. La reincidencia solo se calcula sobre órdenes que se cerraron como resueltas.

| Exclusión | Cómo se reconoce en los datos | Riesgo si no se aplica | Riesgo si se abusa |
|---|---|---|---|
| Avería masiva | Vínculo al problema (`PS-3108`), o creada durante la avería en una casa del equipo caído | Reincidencias falsas para técnicos inocentes | Casi ninguno, si el vínculo lo pone el sistema |
| Daño del cliente o de terceros | Código de causa de la familia «casa del cliente» con foto | Se culpa al técnico por el sillón del cliente | Se esconde una mala instalación detrás del cliente |
| Trabajo que necesita varias visitas | Primera visita cerrada como pendiente o derivada, no como resuelta | Se cuenta dos veces el mismo trabajo | Se deja «pendiente» lo que debía resolverse |

> **Laboratorio interactivo: La avería que ensucia**
>
> Las reparaciones de octubre y noviembre de Las Acacias con su reincidencia por técnico. Agrega una avería masiva en la central Norte, elige el día, la hora y cuánto dura, y mira cuántas reincidencias falsas aparecen y a quién culpan. Después enciende la exclusión por vínculo y la exclusión por tiempo y lugar, y mira cuánto limpia cada una.
>
> Las reparaciones son las de octubre y noviembre del código de ejemplo (sin la avería real del 1 de noviembre); la avería y sus órdenes las simula el laboratorio. Cuentan las reparaciones cerradas dentro de la ventana anterior a la avería, con criterio de cualquier causa. De cada orden creada durante la avería, ocho de cada diez llevan el vínculo; de las que llegan después, tres de cada diez.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html#13-lab-1

### El cálculo completo, de punta a punta

Con las cuatro piezas definidas, el cálculo es un procedimiento de pocos pasos. Escribirlo así es lo que permite que dos áreas lleguen al mismo número.

1. **Tomar las órdenes de origen**: las del tipo que corresponde (reparaciones para la reincidencia de reparación, instalaciones para la falla temprana), cerradas como resueltas en el período y con la ventana ya madura.
2. **Buscar, por cada una, la primera orden posterior en la misma casa** del tipo que se busca (una reparación, en las dos primeras medidas), creada después del cierre de la de origen.
3. **Aplicar la ventana**: si la orden posterior se creó dentro de los N días, es candidata.
4. **Aplicar el criterio**: si se usa misma causa o misma familia, comparar los códigos.
5. **Aplicar las exclusiones**: descartar la candidata si está vinculada a una avería masiva, si cerró como daño del cliente con evidencia o si la de origen no estaba resuelta.
6. **Atribuir**: la reincidencia es de la orden de origen, de su técnico y de su empresa.
7. **Contar**: reincidencias ÷ órdenes de origen, por el corte que se quiera.

*Diagrama: **El cálculo de la reincidencia como un embudo.** De arriba hacia abajo, siete pasos con la cantidad de órdenes que quedan en cada uno, para las reparaciones de octubre en Las Acacias del código de ejemplo. Entran las 270 órdenes del mes; quedan las reparaciones resueltas con ventana madura (las de origen); para cada una se busca la siguiente reparación en la misma casa; la ventana de 15 días deja solo las cercanas; el criterio de misma familia de causa descarta las que fallaron por otra cosa; las exclusiones quitan las de la avería de la tarjeta 5 y las de daño del cliente; lo que queda se atribuye a la orden de origen. Abajo, la cuenta final: 16 reincidencias ÷ 123 órdenes de origen, un 13 %. A la derecha, de qué tabla del FSM sale cada dato: órdenes, códigos de causa, problemas masivos y técnicos.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html#13-diagrama-5))

Esa definición se escribe en un documento corto y se **publica antes de medir**, con sus cuatro piezas («ventana de 15 días desde el cierre, misma familia de causa, atribuida a la orden de origen, sin averías masivas ni daño del cliente con foto»), quién la aprobó y desde cuándo rige. Si cambia a mitad de año, hay que recalcular la historia con la regla nueva.

Mueve tú las piezas y mira el ranking, no solo la tasa: un técnico puede pasar del medio de la tabla al primer puesto solo por cambiar la ventana, y otro, del segundo puesto al último solo por excluir una avería.

> **Laboratorio interactivo: La tasa de reincidencia**
>
> Las reparaciones e instalaciones de octubre en Las Acacias, con sus técnicos propios y las dos cuadrillas de Cuadrillas del Valle. Mueve la ventana (7, 15 o 30 días), elige el criterio (cualquier causa, misma familia o mismo código de causa) y enciende o apaga cada exclusión. Mira cómo cambian la tasa general y el ranking de técnicos y contratistas, y qué técnicos suben o bajan de puesto.
>
> Órdenes de origen: las reparaciones (con garantías) e instalaciones (con traslados) completadas en octubre en el código de ejemplo, con las reparaciones no canceladas que vinieron después, hasta el 30 de noviembre: todas las ventanas ya maduraron. Puesto 1 = el que más reincide, como en la práctica; con la misma tasa, el mismo puesto. «Misma familia» cuenta la vuelta de la misma familia de causa o con causa de la instalación; una instalación no tiene código de causa, así que con «mismo código» nunca reincide. La columna «con 7 días» muestra el puesto con la misma definición y ventana de 7 días; ▲ en rojo es quien sube hacia los primeros puestos al alargar la ventana. En gris, quien tiene menos de 15 órdenes de origen: su tasa se mueve mucho con una sola vuelta.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html#13-lab-2

## Cortar por técnico, contratista, zona, tipo de orden y modelo de equipo

Una tasa general dice si hay un problema. Para saber **dónde** está, hay que cortarla: calcular la misma tasa sobre subconjuntos de las órdenes. Los cortes que más se usan son cinco.

- **Por técnico**: la tasa de cada persona sobre sus órdenes de origen. Es el corte que más se mira y el más peligroso, por lo que viene más abajo.
- **Por contratista**: la tasa de cada empresa, para el pago y la renovación del contrato.
- **Por zona**: la tasa por barrio, por manzana o por caja de la manzana (`NAP-ACA-NN`). Una manzana con mucha reincidencia y técnicos distintos apunta a la planta, no a las personas.
- **Por tipo de orden**: reparaciones de Internet, de voz o de Wi-Fi; instalaciones nuevas o traslados. Cada tipo tiene su tasa normal, y mezclarlos esconde problemas.
- **Por modelo de equipo**: la tasa según la marca y el modelo de la ONT instalada. Si un modelo reincide el doble que los otros, con los mismos técnicos y en las mismas zonas, el problema es el equipo.

Dos cuidados antes de sacar conclusiones de un corte.

**Pocas órdenes, mucho ruido.** Un técnico con 8 reparaciones y 2 reincidencias tiene un 25 %; uno con 80 y 12, un 15 %. ¿El primero es peor? No necesariamente: con 8 órdenes, una sola vuelta más o menos cambia la tasa en más de 12 puntos. Por eso los tableros serios muestran el número de órdenes al lado de la tasa, piden un mínimo (por ejemplo, 20 órdenes de origen) para entrar al ranking y comparan períodos más largos para las personas con poco volumen.

**El reparto de las órdenes no es al azar.** El despachador del [capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html) manda a los técnicos con más experiencia a las casas más difíciles, y esas casas reinciden más. Un técnico senior puede tener más reincidencia que uno nuevo justamente porque le dan los problemas que nadie resolvió. Antes de comparar personas, compara su mezcla de órdenes: tipo, zona y si la casa venía de reincidir.

### Práctica (en la terminal): Calcula la reincidencia por técnico y por zona con pandas

Con el código de ejemplo del curso vas a calcular la reincidencia de reparación y la falla temprana de instalación de Las Acacias con ventanas de 7, 15 y 30 días, por técnico y por zona, y a ver qué pasa con la avería del domingo 1 de noviembre. Necesitas Python 3.11 o más nuevo; el proyecto se descarga de `https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip`, y su `README.md` explica la instalación con un entorno virtual. Los comandos van desde la carpeta `fsm-ejemplo`, con el entorno virtual activado.

```
python -m cap13.reincidencias
python -m cap13.reincidencias --criterio misma
```

El script escribe su definición antes de medir: la base son las órdenes completadas en octubre (así hasta la ventana de 30 días cabe entera en los datos, que llegan al 30 de noviembre); una orden vuelve si la misma casa abre otra reparación, no cancelada, dentro de la ventana contada desde el cierre; se excluyen la avería masiva (`RED-AVERIA-MASIVA`) y la familia «casa del cliente» (`CASA-…`), y la reincidencia se atribuye a quien cerró la primera orden. La parte central es un cruce de cada orden con las reparaciones posteriores de la misma casa:

```
pares = base[["orden", "casa", "cierre", "codigo_causa"]].merge(
    vuelven[["orden", "casa", "creada", "codigo_causa"]], on="casa", suffixes=("", "_vuelve"))
pares = pares[(pares.creada > pares.cierre)
              & (pares.creada <= pares.cierre + pd.Timedelta(days=dias))]
primera = pares.sort_values("creada").drop_duplicates("orden")   # una sola vuelta por orden
base["vuelve"] = base.orden.isin(primera.orden)
```

1. Mira la tabla de tasas por ventana de la reparación y de la instalación: cuánto sube cada una de 7 a 30 días.
2. Compara los dos rankings por técnico (puesto 1 = el que más reincide) y la columna `cambio`.
3. Mira la tabla por zona: `ACA-1` son las manzanas 1 a 16 y `ACA-2`, de la 17 a la 32.
4. Al final, mira la reparación a 30 días con y sin excluir la avería masiva, y fíjate en el puesto de Raúl.
5. Repite con `--criterio misma`, que solo cuenta la vuelta con el mismo código de causa.

**Qué observar:** la reincidencia de reparación pasa del 10,6 % a 7 días al 24,4 % a 30 días, y la falla temprana de instalación, del 3,7 al 11,0 %. Al pasar de 7 a 30 días cambian de puesto 3 de los 6 técnicos de reparación y 5 de los 6 de instalación: Hugo encabeza los dos rankings a 7 días porque sus conectores sucios fallan enseguida, mientras que Lorena sube del 0 % a 7 días al primer puesto a 30 días (30 %), porque sus fallas de Wi-Fi tardan de una a cuatro semanas en aparecer, y Ernesto pasa del 3,3 al 30 %. En la zona `ACA-2`, la de la caja con humedad, las reparaciones reinciden un 34,1 % contra un 4,9 % en `ACA-1`. Sin excluir la avería aparecen 20 reincidencias falsas y Raúl salta del 3,1 al 43,8 %, del último puesto al segundo. Con `--criterio misma`, la falla temprana desaparece: una instalación no tiene código de causa, así que nunca «coincide». Es la razón por la que la regla de misma familia cuenta cualquier vuelta con causa de la instalación.

> **Un caso real.** Un operador FTTH de la región pagaba un bono mensual a sus contratistas según la reincidencia a 30 días, por cualquier causa y sin exclusiones. Durante un trimestre, el contratista que trabajaba en la zona con más tormentas eléctricas perdió el bono tres meses seguidos y amenazó con dejar el contrato. Cuando el área de calidad recalculó con la misma ventana, pero excluyendo las averías masivas de la red y contando solo misma familia de causa, ese contratista pasó del último al segundo lugar. La regla se cambió, se publicó por escrito y se recalcularon los tres meses. La lección: una exclusión que falta puede costar un contratista bueno.

## La reincidencia ante el cliente: en el CRM

La reincidencia también tiene un uso del lado del cliente: un cliente al que la misma falla le pasó dos veces en dos semanas está mucho más cerca de darse de baja. El **CRM** (*Customer Relationship Management*, gestión de la relación con el cliente) usa la historia de casos y órdenes para mostrar una alerta en la ficha del cliente, darle prioridad en la próxima llamada, ofrecer una compensación o sumar puntos a su riesgo de abandono. Ese uso está a fondo en el curso [Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html), en su capítulo de órdenes, garantía y reincidencias.

Aquí, en la operación, sirve para evaluar el trabajo, pagar a los contratistas y encontrar la causa. El cálculo es el mismo, pero el CRM mira al cliente (¿a quién le pasó?) y el FSM mira el trabajo (¿qué visita no aguantó?).

Leonor recalculó octubre con la exclusión de la avería masiva: la reincidencia de reparación del barrio bajó del 41 al 24 %, y Raúl pasó de catorce reincidencias a una, del segundo peor puesto al mejor. Y esa una tampoco era suya: la casa volvió por `RED-NAP-HUMEDAD`, humedad en la caja `NAP-ACA-22`, una pista que el [capítulo 14](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html) sigue hasta su causa. Eso es lo que una buena definición permite: hablar con la persona correcta de la visita correcta.

Lo que te llevas: **la reincidencia es una definición antes que un número: ventana, criterio, atribución y exclusiones se escriben y se publican antes de medir.**

### Pruébate

- **¿Qué diferencia hay entre la reincidencia de reparación y la falla temprana de instalación?**
  Respuesta: La de reparación toma como origen una reparación resuelta y pregunta si el arreglo aguantó; la falla temprana toma como origen una instalación completa y pregunta si la instalación quedó bien. En las dos, lo que se busca después es una reparación en la misma casa.
- **¿Desde cuándo se cuenta la ventana y con qué fecha de la orden nueva se compara?**
  Respuesta: Desde el cierre de la orden de origen, que es cuando el técnico dijo «quedó funcionando», y se compara con la fecha de creación de la orden nueva, que es cuando volvió a fallar.
- **¿Por qué una reparación cerrada el día 28 no entra en la tasa a 30 días de ese mes?**
  Respuesta: Porque su ventana todavía no maduró: contaría como «no reincidió» aunque pueda reincidir en los días siguientes, y la tasa saldría más baja de lo real.
- **Una casa tuvo una instalación de una cuadrilla contratista el día 0 y una reparación de Raúl el día 6. Con la atribución a la visita de origen, ¿a quién se le carga?**
  Respuesta: A la instalación del día 0, como falla temprana de esa cuadrilla y de su contratista. Raúl solo carga con una reincidencia si su propia reparación vuelve a fallar dentro de la ventana.
- **¿Por qué se excluyen las órdenes vinculadas a una avería masiva como la caída de la tarjeta 5?**
  Respuesta: Porque la falla no viene del trabajo del técnico anterior sino de la red; sin la exclusión, cada orden abierta durante la avería sería una reincidencia falsa para quien visitó esa casa en los días previos.
- **Un técnico tiene 25 % de reincidencia con 8 órdenes y otro, 15 % con 80. ¿Qué precaución hay que tener antes de decir que el primero es peor?**
  Respuesta: Que con tan pocas órdenes una sola vuelta mueve la tasa más de 12 puntos; hay que mostrar el número de órdenes, exigir un mínimo para el ranking o mirar un período más largo, y comparar también la mezcla de órdenes que recibió cada uno.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la curva de la bañera en confiabilidad y qué dice sobre cuándo fallan más los equipos y las instalaciones?
   Pista: busca «curva de la bañera tasa de fallos».
2. ¿Qué es un intervalo de confianza para una proporción y cómo se calcula para una tasa de 2 reincidencias en 8 órdenes?
   Pista: busca «intervalo de Wilson para proporciones».
3. ¿Qué es la paradoja de Simpson y cómo puede hacer que un técnico parezca peor en el total y mejor en cada zona?
   Pista: busca «paradoja de Simpson ejemplo».
4. ¿Qué son el MTBF y el MTTR y en qué se diferencian de una tasa de reincidencia?
   Pista: busca «MTBF MTTR definición».
5. ¿Cómo funciona una unión «por el más cercano hacia adelante» en el tiempo, como `merge_asof` de pandas, y por qué sirve para buscar la orden siguiente de cada casa?
   Pista: busca «pandas merge_asof direction forward».

### Para saber más

- [Fuerza de campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Gestión de servicio y averías masivas, capítulo 10 del curso OSS](https://aaramirez.github.io/oss/10-gestion-de-servicio.html) · lectura
- [«No tengo Internet», capítulo 42 de Cómo funciona un telco](https://aaramirez.github.io/telco/42-no-tengo-internet.html) · lectura
- [pandas: merge_asof (inglés)](https://pandas.pydata.org/docs/reference/api/pandas.merge_asof.html) · referencia
