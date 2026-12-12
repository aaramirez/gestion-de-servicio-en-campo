---
titulo: "Auditoría de calidad: fotos revisadas, visitas de control y encuestas"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 11 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Auditoría de calidad: fotos revisadas, visitas de control y encuestas

*Nadie puede volver a cada casa a revisar el trabajo. Este capítulo muestra cómo un FSM decide qué revisar, cómo se revisan las fotos de cierre, cuándo hace falta ir en persona, qué hacer con la nota del cliente y cómo se arma el puntaje de calidad de cada técnico y de cada contratista.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html.

Viernes, cuatro de la tarde. Leonor, la supervisora de campo de la central Norte, tiene dos horas reservadas para la calidad de la semana. En Las Acacias se cerraron 54 órdenes: instalaciones, reparaciones, retiros. Cada una trae entre cuatro y ocho fotos. Revisarlas todas son más de trescientas fotos, y Leonor sabe que después de la foto número cien ya no mira con la misma atención.

Así que no las revisa todas. El FSM le propone quince órdenes: cinco de Hugo, de Cuadrillas del Valle, que la semana pasada tuvo dos rechazos; cuatro de Ramón, la otra cuadrilla del contratista; y seis repartidas entre los técnicos propios. En la tercera orden de Hugo, la foto de la acometida muestra el cable tenso de poste a fachada, sin grapas y sin la curva de reserva. Leonor la rechaza, elige el motivo «acometida sin grapas» y el FSM crea una orden de corrección para Cuadrillas del Valle con plazo de 72 horas.

Este capítulo cuenta cómo se audita el trabajo de campo sin volver a cada casa: qué se audita, cómo se revisan las fotos, cuántas órdenes hay que mirar y de quién, cuándo hace falta una visita en persona, qué hacer con la nota del cliente y cómo todo eso termina en un puntaje de calidad.

## El inspector de obra

> **Imagínalo así.** En la construcción de un edificio, el inspector de obra no revisa cada ladrillo. Pasa por la obra unas horas por semana y mira donde más importa: los encofrados antes de llenar con hormigón, las uniones de las vigas, los pisos que hizo la cuadrilla nueva. Si encuentra un problema, no lo arregla él: lo anota en el libro de obra, pide la corrección y vuelve a mirar ese mismo punto la semana siguiente. Y con el tiempo sabe qué cuadrilla necesita más visitas y cuál casi ninguna.

La **auditoría de calidad** (*quality audit*) en campo funciona igual. No se revisa todo: se revisa una **muestra** (*sample*) elegida con criterio, se mira lo que más importa con una lista fija, y cada hallazgo vuelve como una corrección y como un aprendizaje. Lo que el FSM agrega es memoria y aritmética: recuerda qué encontró en cada técnico y calcula dónde conviene mirar la semana siguiente.

## Qué se audita

Una orden cerrada se puede auditar en cinco dimensiones. Cada una tiene su evidencia y su forma de revisarla:

| Dimensión | Qué se revisa | Evidencia | Cómo se revisa |
|---|---|---|---|
| Instalación prolija | Acometida fijada con grapas, curva de reserva, roseta firme, caja NAP ordenada y etiquetada | Fotos de la acometida, la roseta y la caja | Revisión de fotos; visita si hay duda |
| Mediciones | Potencia en la roseta dentro del umbral de −24 dBm, prueba de velocidad por cable | La foto del medidor y los valores en la orden | Automática: el FSM compara con el umbral |
| Fotos | Que estén todas, nítidas y del lugar correcto | Las fotos y sus metadatos (hora y ubicación) | Revisión de fotos |
| Materiales | Que lo consumido coincida con lo que se ve | El consumo de la orden contra las fotos | Revisión cruzada con el inventario |
| Trato al cliente | Puntualidad, explicación, limpieza, respeto | La encuesta y los reclamos | La voz del cliente |

Dos de las cinco no necesitan a una persona. Las **mediciones** las revisa el FSM solo, porque son números: si la potencia guardada con la orden está fuera del umbral, la orden se marca sin que nadie mire (capítulo [Medir y activar](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html)). Los **materiales** también se cruzan solos con el inventario de la camioneta (capítulo [Inventario en campo](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)). Las otras tres, la instalación prolija, las fotos y el trato, necesitan ojos humanos o, cada vez más, ayuda de una máquina.

*Diagrama: **Cinco dimensiones, tres maneras de revisarlas.** A la izquierda, una orden cerrada con su evidencia: fotos, mediciones, consumo de materiales y la encuesta del cliente. En el centro, las cinco dimensiones de la tabla. A la derecha, tres carriles de revisión: automática (el FSM compara mediciones y materiales con reglas, sobre el cien por ciento de las órdenes), revisión de fotos (una persona, sobre una muestra) y visita en campo (sobre una muestra mucho más chica). Las flechas muestran qué dimensión va a qué carril; la punteada, que la instalación prolija también se mira en la visita. En cada carril, su alcance y su costo por orden, de casi cero a una hora de supervisor.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html#11-diagrama-1))

## Revisión de fotos

La foto es la evidencia más barata del trabajo de campo: el técnico la toma en segundos y una persona la revisa en otros pocos, desde una oficina, sin manejar hasta Las Acacias. Para que sirva, la revisión necesita tres cosas.

**Una lista de chequeo por tipo de foto.** El auditor no mira «si está bien»: responde preguntas cerradas. En Fibra Ejemplo, la lista de la acometida pregunta si el cable está fijado con grapas cada pocos metros y si deja una curva de reserva antes de entrar a la casa; la de la caja NAP, si está ordenada y si el puerto lleva la etiqueta del cliente; la de la roseta, si la foto es nítida y se ve el conector; la de la medición, si se lee el valor del medidor. Cada «no» es un **motivo de rechazo** (*rejection reason*) de una lista fija, con la misma lógica que el catálogo de códigos del capítulo [Cierre y códigos](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html): «foto de la roseta borrosa», «acometida sin grapas», «sin foto de la medición», «caja NAP desordenada», «falta la etiqueta del cliente en la caja NAP», «cable sin curva de reserva».

**Metadatos que se revisan solos.** Cada foto que toma la app lleva la hora, la ubicación del teléfono y el identificador de la orden (capítulo [La app del técnico](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)). El FSM comprueba sin ayuda que la foto se tomó durante la visita y a pocos metros de la casa, y que no es la misma foto subida en dos órdenes. Ese control evita la trampa más vieja de todas: la foto bonita de una instalación ajena.

**Auditores que coinciden.** Dos personas que miran la misma foto con la misma lista deberían decidir lo mismo. Si no lo hacen, el técnico recibe rechazos según quién le tocó, y deja de confiar en la auditoría. Por eso los auditores se **calibran** (*calibration*): cada cierto tiempo revisan juntos el mismo lote de fotos, comparan sus decisiones y discuten las diferencias hasta que la lista quede clara. La coincidencia se mide con un porcentaje simple o con un índice que descuenta lo que coincidirían por azar.

Pruébalo con veinte fotos de cierre de Las Acacias.

> **Laboratorio interactivo: Revisor de fotos**
>
> Revisa veinte fotos de cierre de Las Acacias con la lista de chequeo de cada tipo (roseta, acometida, caja NAP y medición). Aprueba o rechaza cada una. Al terminar, compara tus decisiones con las de Leonor y mira en cuáles no coinciden y por qué.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html#11-lab-1

### La ayuda de la visión por computador

Revisar fotos a mano no escala: con cientos de órdenes por día, una persona solo puede mirar una parte. La **visión por computador** (*computer vision*), la rama de la inteligencia artificial que enseña a las computadoras a interpretar imágenes, puede revisar el cien por ciento de las fotos en busca de lo evidente: una foto borrosa, una foto oscura, una caja NAP sin etiqueta, un medidor cuyo valor se puede leer y comparar con el que cargó el técnico. Lo que la máquina marca como dudoso pasa a una persona.

El reparto que funciona es ese: la máquina filtra todo y la persona decide lo difícil. Un modelo que aprueba solo sin que nadie lo revise termina aprendiendo los errores de las fotos con que se entrenó. Cómo se entrenan y se evalúan esos modelos está en el curso [Visión por computador](https://aaramirez.github.io/vision-por-computador/temario.html).

## Muestreo: cuántas órdenes revisar y de quién

Si no se revisa todo, hay que decidir cuántas órdenes y cuáles. La pregunta de fondo es estadística: **¿con qué probabilidad encuentro un problema que existe?**

Supón que Hugo deja un error de instalación en una de cada cuatro órdenes (25 %) y que Leonor revisa cinco de sus órdenes por semana, elegidas al azar. La probabilidad de que ninguna de las cinco tenga error es 0,75 × 0,75 × 0,75 × 0,75 × 0,75, más o menos 0,24. Es decir, Leonor encuentra al menos un error de Hugo tres semanas de cada cuatro. Si en cambio el técnico se equivoca en una de cada cincuenta órdenes (2 %), con cinco órdenes por semana lo detecta menos de una semana de cada diez: la mayoría de las semanas, su muestra sale limpia aunque el problema exista.

La fórmula general es una sola línea:

> probabilidad de encontrar al menos un error = 1 − (1 − tasa de error) elevado al número de órdenes revisadas

De ahí salen dos reglas prácticas. La primera: **una muestra chica encuentra los problemas grandes y casi nunca los chicos.** Para ver una tasa del 2 % con un 90 % de probabilidad hacen falta unas 115 órdenes, más de las que un técnico cierra en un mes. La segunda: **la muestra se tiene que mover hacia donde están los problemas.** Revisar lo mismo a todos gasta la mayor parte del esfuerzo en técnicos que casi no fallan.

*Diagrama: **La probabilidad de encontrar al menos un error, según cuántas órdenes se revisan.** El eje horizontal va de 0 a 50 órdenes revisadas; el vertical, de 0 a 100 % de probabilidad. Cuatro curvas, una por tasa de error real: 25 % (la de Hugo), 10 %, 5 % y 2 %. La curva de 25 % pasa el 90 % con 8 órdenes; la de 10 %, con 22; la de 5 %, con 45; la de 2 % no llega al 70 % ni con 50 órdenes. Una línea horizontal punteada marca el 90 %. Abajo, la lectura: los problemas grandes se ven con muestras chicas; los chicos necesitan muestras que casi nunca se pagan.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html#11-diagrama-2))

Esa es la idea del **muestreo dirigido** (*risk-based sampling*): cada semana, el peso de cada técnico en el sorteo depende de lo que se encontró antes. Quien tuvo rechazos recientes pesa más; quien lleva semanas limpio pesa menos, pero nunca cero, porque un técnico que sabe que nunca lo van a revisar deja de cuidar las fotos. Se suma también el peso de lo nuevo: un técnico recién llegado, un contratista que acaba de entrar a la zona o un tipo de orden que cambió de procedimiento.

Las bases del muestreo (aleatorio, estratificado, por conglomerados) y el control estadístico de calidad están a fondo en el curso [Muestreo y control de calidad](https://aaramirez.github.io/mate-muestreo/temario.html). Aquí basta con mover los números y ver qué pasa.

> **Laboratorio interactivo: ¿Cuántas audito?**
>
> Mueve el tamaño de la muestra semanal y la tasa de errores real de un contratista, y mira con qué probabilidad lo detectas en una semana, cuántos errores esperas encontrar y cuántas semanas pasan, en promedio, antes de verlo. Compara con un contratista que se equivoca poco.
>
> Se supone que las órdenes se eligen al azar y que cada una tiene error con la misma probabilidad. Probabilidad de ver al menos uno = 1 − (1 − tasa) elevado a n.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html#11-lab-2

### Práctica (en la terminal): Sortea la muestra semanal con más peso a quien tuvo rechazos

Con el código de ejemplo del curso, vas a sortear la muestra de auditoría de una semana de dos maneras, pareja (todas las órdenes pesan igual) y con peso (cada cuadrilla pesa según sus rechazos de las semanas anteriores), y a comparar cuántos errores encuentra cada una con el mismo esfuerzo. El archivo `datos/auditorias.csv` trae la revisión de fotos de todas las órdenes completadas, como si se pudiera saber de antemano qué encontraría cada revisión: así se puede medir cada forma de sortear. Necesitas Python 3.11 o más nuevo y el proyecto `fsm-ejemplo` instalado como dice su `README.md`. Los comandos van desde la carpeta `fsm-ejemplo`, con el entorno virtual activado.

```
python -m cap11.muestreo
python -m cap11.muestreo --semana 2026-11-23 --muestra 15
```

El corazón de la solución (`cap11/muestreo.py`) es el peso de cada cuadrilla, que nunca llega a cero aunque no haya tenido rechazos, y un sorteo sin repetir con esas probabilidades:

```
def pesos_por_cuadrilla(historia):
    g = historia.groupby("tecnico").agg(revisadas=("orden", "count"),
                                         rechazos=("resultado", lambda s: (s == "rechazada").sum()))
    g["peso"] = (g.rechazos + 1) / (g.revisadas + 2)
    return g

def sortear(semana, n, pesos, rng):
    p = None if pesos is None else semana.tecnico.map(pesos).fillna(pesos.mean()).to_numpy()
    if p is not None:
        p = p / p.sum()
    elegidas = rng.choice(len(semana), size=min(n, len(semana)), replace=False, p=p)
    return semana.iloc[elegidas]
```

1. Corre el primer comando y compara, para la semana del 16 de noviembre, cuántos errores encuentra en promedio cada forma de sortear.
2. Mira la tabla por técnico: cuántas órdenes de cada uno revisa cada sorteo.
3. Corre el segundo comando, con otra semana y una muestra de 15, y mira si la ventaja del sorteo con peso se mantiene.

**Qué observar:** en la semana del 16 de noviembre, 5 de las órdenes completadas tienen error. Revisando 20, el sorteo parejo encuentra en promedio 1,9 errores y el sorteo con peso, 3,2, con el mismo esfuerzo; con el sorteo parejo, casi una semana de cada diez no se encuentra ninguno. El sorteo con peso revisa casi el doble de órdenes de Hugo, que tiene una tasa de rechazo de más del 20 %, y algo más de Ramón, la otra cuadrilla de Cuadrillas del Valle; los técnicos propios siguen apareciendo, con menos órdenes cada uno: nadie queda fuera del sorteo.

## Visitas de auditoría y la orden de corrección

Hay cosas que una foto no muestra: si la acometida roza contra una canaleta metálica, si la roseta está en el lugar que se acordó con el cliente, si el técnico dejó restos de cable en el jardín. Para eso existe la **visita de auditoría** (*field audit*): un supervisor, o un auditor del área de calidad, va a la casa después de la instalación, con permiso del cliente, y revisa con la misma lista que las fotos y unas preguntas más.

La visita es cara, una hora o más de una persona más el traslado, así que se reserva para tres casos: las órdenes cuya foto dejó dudas, una muestra chica de cada contratista nuevo y las casas que reclamaron pocos días después de la instalación. En Fibra Ejemplo, Leonor hace unas cinco visitas por semana en Las Acacias.

Cuando la foto o la visita encuentran algo mal, el hallazgo no termina en una anotación. El FSM crea una **orden de corrección** (*rework order*): una orden nueva, vinculada a la original, asignada a quien hizo el trabajo, con un plazo (en Fibra Ejemplo, 72 horas) y sin costo para el cliente. Si el que corrige es el contratista, la visita no se le paga; si no corrige en el plazo, la hace otra cuadrilla y el costo se le descuenta. La corrección se cierra con fotos nuevas que se revisan siempre, no por muestra.

*Diagrama: **De un hallazgo a una corrección y a una capacitación.** Cinco participantes: Leonor (auditora), el FSM, el contratista, Hugo (técnico) y el área de capacitación; el tiempo corre hacia abajo. ① Leonor rechaza la foto de la acometida con el motivo «acometida sin grapas». ② El FSM crea una orden de corrección vinculada a la instalación, con plazo de 72 horas y costo cero para el cliente, y la asigna a Cuadrillas del Valle. ③ El contratista se la despacha a Hugo. ④ Hugo corrige y cierra con fotos nuevas. ⑤ El FSM pide revisión obligatoria de esas fotos y Leonor las aprueba. ⑥ Al cerrar el mes, el FSM suma los rechazos por motivo y técnico: Hugo acumula tres «acometida sin grapas», y el área de capacitación lo cita a un módulo práctico de fijación de acometidas. ⑦ La semana siguiente, el muestreo dirigido le da más peso a Hugo. A la derecha, las fases: hallazgo, corrección y aprendizaje.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html#11-diagrama-3))

## La voz del cliente: encuestas después de la visita

El cliente ve cosas que ni la foto ni la visita de auditoría ven: si el técnico llegó a la hora, si le explicó cómo funciona el Wi-Fi, si dejó la casa limpia, si lo trató con respeto. Por eso, después de cada visita, muchos operadores le preguntan.

**Cuándo preguntar.** Lo bastante cerca para que el cliente se acuerde y lo bastante lejos para que haya usado el servicio: Fibra Ejemplo manda la encuesta unas horas después del cierre, el mismo día. Se pregunta poco: una nota de satisfacción del 1 al 5 (lo que se suele llamar **CSAT**, *Customer Satisfaction Score*, puntaje de satisfacción del cliente), y una pregunta abierta, «¿qué podríamos haber hecho mejor?». A veces se agrega la pregunta de si recomendaría el servicio, que da el **NPS** (*Net Promoter Score*, índice neto de recomendación), aunque esa mide más la relación con la empresa que la visita.

**Quién la envía.** No el FSM. El FSM publica el cierre de la orden (capítulo [Cierre y códigos](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html)) y el **CRM** (*Customer Relationship Management*, gestión de la relación con el cliente), que sabe cómo y cuándo se le puede escribir a cada cliente, manda la encuesta por el canal que corresponda. La nota vuelve al FSM pegada a la orden. El envío, los canales y las reglas de contacto son del curso [Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html).

**Qué hacer con la nota.** Una nota baja (1 o 2) no se archiva: dispara una revisión de esa orden, con prioridad sobre el muestreo, y muchas veces una llamada al cliente. Si la nota baja habla del trabajo técnico, la orden pasa a la revisión de fotos o a una visita; si habla del trato o de la puntualidad, va a la conversación con el técnico o con el despacho, porque una llegada tarde suele ser culpa de la ruta y no de quien maneja (capítulo [Rutas](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html)).

Hay que leer las encuestas con dos cuidados. Responde una minoría de los clientes, y no al azar: contestan más los muy contentos y los muy enojados. Y la nota mezcla cosas que el técnico no controla, como el tiempo que esperó la cita o un problema con la factura. Por eso la encuesta pesa en el puntaje, pero nunca decide sola.

## El puntaje de calidad por técnico y por contratista

Todo lo anterior termina en un número por persona y por empresa: el **puntaje de calidad** (*quality score*). Sirve para tres cosas: para que cada técnico sepa cómo está, para que el muestreo sepa a quién mirar más y para el bono por calidad de los contratistas (capítulo [Causa raíz y contratistas](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html)).

Fibra Ejemplo lo arma con cuatro componentes, cada uno en una escala de 0 a 100:

- **Fotos aprobadas** (40 %): la parte de las órdenes revisadas que pasó la revisión de fotos.
- **Sin reincidencia** (30 %): la parte de sus órdenes que no volvió en 30 días, con las exclusiones del capítulo [Reincidencias](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html).
- **Satisfacción del cliente** (20 %): el promedio de las encuestas, llevado a la escala de 0 a 100.
- **Visitas de auditoría aprobadas** (10 %): pesa poco porque son pocas.

Tres reglas hacen que el puntaje sea justo. **Se calcula con suficientes órdenes**: un técnico con cuatro órdenes revisadas no tiene puntaje, tiene «datos insuficientes», porque una sola foto mala lo hundiría. **Se compara con el propio pasado, no solo con los demás**: el técnico que sube de 72 a 85 merece saberlo, aunque otro tenga 90. **Se publica con su detalle**: el técnico ve qué fotos le rechazaron y por qué motivo, para poder corregir.

*Diagrama: **El puntaje de calidad, componente por componente.** Una barra horizontal apilada por técnico de Las Acacias, de 0 a 100 puntos, con los cuatro componentes en sus colores: fotos aprobadas (40 %), sin reincidencia (30 %), satisfacción (20 %) y visitas de auditoría (10 %). Los técnicos propios quedan entre 84 y 92 puntos; Ramón, de Cuadrillas del Valle, en 80; Hugo, en 66, con el tramo de fotos aprobadas mucho más corto que el resto. A la derecha, el puntaje de cada contratista como promedio ponderado por órdenes de sus técnicos: Fibra Ejemplo (técnicos propios) 88 y Cuadrillas del Valle 73. Lorena aparece en gris con «datos insuficientes» en la visita de auditoría.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html#11-diagrama-4))

El puntaje del contratista no es el promedio simple de sus técnicos, sino el promedio ponderado por las órdenes que hizo cada uno: si Hugo hace más órdenes que Ramón, su puntaje pesa más. Y conviene mirarlo junto a los indicadores de velocidad del capítulo [Indicadores](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html): un contratista que mejora su productividad mientras su puntaje de calidad cae está ganando tiempo a costa de las casas.

> **Un caso real.** Un operador FTTH de la región revisaba las fotos de un porcentaje fijo de las órdenes de cada contratista, el mismo para todos, y aun así seguía encontrando acometidas mal fijadas en las reparaciones de los meses siguientes. Al mirar los datos de un año, notó que casi todos los rechazos venían de pocos técnicos, y que a esos técnicos se les revisaban tan pocas órdenes como a los demás. Pasó a un muestreo dirigido por historial de rechazos, con un mínimo para todos, y agregó una regla: cada rechazo genera una orden de corrección a cargo del contratista. Con el mismo equipo de auditores encontró casi el doble de problemas en el primer trimestre, y en el segundo la tasa de rechazos de los técnicos más observados bajó a la mitad: la corrección a su costo les enseñó más rápido que cualquier charla.

> **En la práctica.** Si te toca auditar, empieza por la lista de chequeo y por la calibración, no por el muestreo: una muestra perfecta revisada con criterios distintos no sirve. Revisa en grupo veinte fotos una vez al mes, discute las diferencias y ajusta la lista. Si eres técnico, la mejor forma de que te revisen menos es que tus fotos sean fáciles de aprobar: nítidas, del lugar correcto, una por cada punto de la lista. Y si trabajas con contratistas, publica el método de muestreo: saber que la muestra se mueve hacia los rechazos es en sí mismo un incentivo para no tenerlos.

La regla con la que termina este capítulo es la del inspector de obra: **la calidad se audita con una muestra que se mueve hacia donde están los problemas, y cada hallazgo vuelve como corrección y como capacitación.**

### Pruébate

- **¿Qué dos dimensiones de la auditoría puede revisar el FSM sin una persona?**
  Respuesta: Las mediciones, comparándolas con el umbral de aceptación, y los materiales, cruzando el consumo de la orden con el inventario.
- **¿Para qué sirven los metadatos de una foto de cierre?**
  Respuesta: Para comprobar sin una persona que la foto se tomó durante la visita, cerca de la casa y para esa orden, y que no es una foto repetida de otra orden.
- **Un técnico se equivoca en el 10 % de sus órdenes y se le revisan 10 por semana al azar. ¿Con qué probabilidad se encuentra al menos un error en una semana?**
  Respuesta: 1 − 0,9¹⁰ ≈ 0,65, es decir, unas dos semanas de cada tres.
- **¿Por qué el muestreo dirigido nunca le pone peso cero a un técnico sin rechazos?**
  Respuesta: Porque un técnico que sabe que nunca lo van a revisar deja de cuidar el trabajo, y porque una racha limpia con pocas órdenes revisadas no prueba que no haya errores.
- **¿Qué es una orden de corrección y a quién se le asigna?**
  Respuesta: Una orden nueva, vinculada a la original, para corregir un hallazgo de auditoría; se asigna a quien hizo el trabajo, con plazo y sin costo para el cliente.
- **¿Por qué una nota baja en la encuesta no se usa sola para castigar al técnico?**
  Respuesta: Porque responde una minoría que no es al azar y porque la nota mezcla cosas que el técnico no controla, como la espera de la cita o la factura.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el índice kappa de Fleiss y en qué se diferencia del de Cohen cuando hay más de dos auditores?
   Pista: busca «kappa de Fleiss varios evaluadores».
2. ¿Qué es el muestreo de aceptación por atributos y qué dice la norma ISO 2859-1?
   Pista: busca «ISO 2859-1 AQL muestreo».
3. ¿Cómo se calcula el NPS y por qué se restan los detractores de los promotores?
   Pista: busca «Net Promoter Score cálculo».
4. ¿Qué es el sesgo de no respuesta en una encuesta y cómo se corrige con ponderación?
   Pista: busca «sesgo de no respuesta ponderación encuestas».
5. ¿Qué metadatos guarda una foto en formato EXIF y cuáles se pueden falsificar?
   Pista: busca «metadatos EXIF GPS fecha manipulación».

### Para saber más

- [OSS, cap. 9: «La fuerza de trabajo en campo»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [OSS y BSS, capítulo 36 de Cómo funciona un telco](https://aaramirez.github.io/telco/36-oss.html) · lectura
- [Generator.choice de NumPy: sorteo con probabilidades (inglés)](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.choice.html) · referencia
- [Documentación de pandas: agrupar y resumir (inglés)](https://pandas.pydata.org/docs/user_guide/groupby.html) · referencia
