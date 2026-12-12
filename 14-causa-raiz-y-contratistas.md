---
titulo: "De la reincidencia a la causa raíz: pagar, capacitar y corregir"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 14 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# De la reincidencia a la causa raíz: pagar, capacitar y corregir

*Saber cuánto se vuelve no alcanza: hay que saber por qué. Este capítulo sigue las reincidencias de Las Acacias hasta su causa con los cinco porqués, el Pareto y la espina de pescado, arma la liquidación de un contratista con baremo, bonos y descuentos, y muestra cómo un incentivo mal pensado enseña a esconder la falla en lugar de arreglarla.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html.

Leonor ya tiene su número limpio. Con la definición del [capítulo 13](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html), sin la avería de la tarjeta 5 y con la ventana de 15 días, la reincidencia de las reparaciones de octubre en Las Acacias quedó en un 16,3 %. Es más de lo que Fibra Ejemplo se propuso, y la gerencia le pide tres cosas para la reunión del viernes: por qué pasa, qué se le descuenta a Cuadrillas del Valle en la liquidación del mes y qué se va a hacer para que baje.

Las tres preguntas parecen distintas y no lo son. Si Leonor no sabe por qué se vuelve, el descuento castiga al azar y la capacitación enseña lo que no hace falta. Si el descuento está mal pensado, el contratista aprende a cerrar las órdenes de modo que no cuenten, y el número baja sin que la falla se arregle. Y si la corrección no se mide, nadie sabe si sirvió. Este capítulo recorre ese camino: de la reincidencia a la causa, de la causa al pago y a la capacitación, y de ahí al cambio que cierra el lazo.

> **Imagínalo así.** Un paciente vuelve al consultorio cada mes con la misma tos. Un médico le receta otra vez el jarabe: la tos se calma y el mes siguiente vuelve. Otro médico pregunta: ¿cuándo empezó?, ¿en qué trabaja?, ¿hay humedad en su casa? Descubre que el paciente duerme en un cuarto con moho y que la tos no se va a ir con ningún jarabe. El primer médico atendió muchas consultas; el segundo resolvió el problema. Con las reincidencias pasa lo mismo: cada visita repetida se puede atender con otra visita, o se puede preguntar por qué la casa vuelve.

## Buscar la causa raíz: los cinco porqués, el Pareto y la espina de pescado

La **causa raíz** (*root cause*) es la causa que, si se corrige, hace que la falla deje de repetirse. No es la primera que aparece. Si una **ONT** (*Optical Network Terminal*, terminal de red óptica), el equipo de la casa donde termina la fibra, se queda sin luz porque el conector de la roseta está sucio, «conector sucio» es la causa inmediata; la causa raíz puede ser que el técnico no tenía limpiador en la camioneta, o que el checklist no pide limpiar, o que el modelo de roseta junta polvo. Limpiar el conector arregla esa casa; corregir la causa raíz arregla las cien siguientes.

El **análisis de causa raíz** (*root cause analysis*, **RCA**) tiene muchas técnicas. Tres alcanzan para casi todo el trabajo de campo, y se usan juntas: el Pareto dice **dónde** mirar, los cinco porqués **bajan** desde una falla concreta hasta su raíz, y la espina de pescado **ordena** las causas posibles para que no se escape ninguna.

### El Pareto: pocas causas explican casi todo

El **diagrama de Pareto** (*Pareto chart*) ordena las causas de mayor a menor según cuántas veces aparecen, y dibuja encima una línea con el porcentaje acumulado. Se llama así por el economista Vilfredo Pareto, que observó que una pequeña parte de la población tenía la mayor parte de la tierra. En calidad, la observación se volvió regla práctica: **unas pocas causas explican la mayoría de los casos** (la famosa proporción «80/20», que es una tendencia, no una ley exacta).

Para armarlo con las reincidencias del mes, se toman las órdenes que reincidieron, se cuentan por el código de causa de la orden nueva, se ordenan de mayor a menor y se suma el porcentaje. La línea acumulada dice cuántas causas hay que atacar para cubrir la mitad, o el 80 %, de las vueltas. En el ejemplo de Leonor, con las 61 visitas repetidas de octubre y noviembre (ventana de 30 días, sin la avería masiva ni el daño del cliente), la primera causa es `EQUIPO-ONT-FALLA`, con 21 (un 34 %), seguida de `RED-NAP-HUMEDAD`, con 18, y de `INST-CONECTOR-SUCIO`, con 14: las dos primeras ya explican casi dos de cada tres vueltas, y con la tercera se pasa del 80 %.

Un Pareto se puede hacer por cualquier columna, no solo por la causa: por técnico, por caja de la manzana, por modelo de ONT. Lo interesante aparece al **cruzar**: filtrar el Pareto de causas para una sola zona, o el de cajas para un solo modelo de equipo. Si la causa «sin luz en la ONT» se concentra en una caja, mira la caja; si se reparte por todo el barrio pero en un solo modelo, mira el equipo.

> **Laboratorio interactivo: Pareto de causas**
>
> Las visitas repetidas de octubre y noviembre en Las Acacias. Elige qué contar (causa, técnico, caja de la manzana o modelo de ONT) y filtra por zona, por técnico o por modelo de equipo. Mira el Pareto con su línea acumulada y encuentra la causa que explica la mitad de las visitas repetidas, y si es de una persona, de un equipo o de un lugar.
>
> Las 61 visitas repetidas del código de ejemplo, con la misma definición de la práctica: ventana de 30 días, cualquier causa, sin la avería masiva y sin causas de la casa del cliente, para órdenes de origen completadas en octubre y noviembre. La caja y el modelo son los de la casa que volvió. Las barras muestran hasta diez categorías.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html#14-lab-1

### Los cinco porqués: bajar desde una falla

Los **cinco porqués** (*five whys*) son una técnica que viene de la industria automotriz japonesa: se toma una falla concreta y se pregunta «¿por qué?» hasta llegar a algo que se pueda corregir y que no sea «alguien se equivocó». Cinco es una costumbre, no una regla: a veces bastan tres y a veces hacen falta siete.

Un ejemplo con una reincidencia de la manzana 22 de Las Acacias, la de la caja `NAP-ACA-22`:

1. **¿Por qué volvimos a la casa?** Porque la ONT perdió la señal a los nueve días de la instalación.
2. **¿Por qué perdió la señal?** Porque la potencia bajó de −21,5 a −29 dBm: entró agua en el conector de la caja de la manzana.
3. **¿Por qué entró agua?** Porque el puerto de la caja quedó sin su tapa de goma.
4. **¿Por qué quedó sin tapa?** Porque las cajas de ese lote traen la tapa suelta y se cae al abrir la puerta de la caja.
5. **¿Por qué nadie lo vio?** Porque el checklist de cierre pide la foto de la roseta, pero no la del puerto de la caja.

La causa inmediata era el agua; la raíz son dos: un material (la tapa suelta del lote) y un método (el checklist sin la foto del puerto). Ninguna de las dos se arregla regañando al técnico. Fíjate en la regla de oro: **si la respuesta a un porqué es «el técnico se equivocó», hay que preguntar uno más**: ¿por qué fue posible equivocarse?, ¿qué lo habría evitado?

*Diagrama: **Cinco porqués de una falla temprana.** Una columna de cinco cajas unidas por flechas hacia abajo, cada una con su pregunta «¿por qué?» a la izquierda y la respuesta a la derecha. Arriba, la falla: volvimos a la casa a los nueve días. Luego, la ONT perdió la señal (−29 dBm); entró agua en el conector de la caja de la manzana; el puerto quedó sin tapa de goma; las cajas de ese lote traen la tapa suelta; el checklist no pide la foto del puerto. Las dos últimas cajas están marcadas como causas raíz: una de material y otra de método. A la derecha, en gris, la respuesta que habría cortado el análisis antes de tiempo: «el técnico no cerró bien la caja».* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html#14-diagrama-1))

### La espina de pescado: que no se escape ninguna causa

El **diagrama de espina de pescado** (*fishbone diagram*), también llamado **diagrama de Ishikawa** por Kaoru Ishikawa, el ingeniero japonés que lo popularizó, pone la falla en la cabeza del pescado y las causas posibles en espinas agrupadas por familias. En la industria se usan las «6 M»: mano de obra, máquina, método, material, medición y medio ambiente. En el trabajo de campo de un operador se adaptan así:

- **Personas**: habilidad, experiencia, capacitación, apuro.
- **Equipo**: modelo de ONT, firmware, router, fuente de alimentación.
- **Método**: el checklist, el procedimiento, el orden de los pasos, las validaciones del cierre.
- **Material**: conectores, latiguillos, cajas, grapas, limpiador.
- **Medición**: el medidor de potencia, el umbral de aceptación de −24 dBm, la prueba de velocidad.
- **Lugar**: la caja de la manzana, la acometida, la humedad, la casa del cliente.

La espina se arma en una reunión corta con quienes conocen el trabajo: técnicos, despacho, calidad. Su valor no es el dibujo sino la disciplina: obliga a pensar en las seis familias antes de concluir que el problema es «el técnico».

*Diagrama: **La espina de pescado de las fallas tempranas de Las Acacias.** A la derecha, la cabeza: «la instalación falla en los primeros 15 días». Una línea horizontal hacia la izquierda es la columna, y de ella salen seis espinas, tres arriba y tres abajo: personas (conectorización sin práctica, apuro a fin de día), equipo (un modelo de ONT con fallas de fuente), método (checklist sin foto del puerto de la caja), material (tapas de goma sueltas en un lote de cajas), medición (potencia medida en la ONT y no en la roseta) y lugar (una caja de manzana que junta agua). Las espinas de equipo y de lugar están resaltadas: son las que el Pareto del mes señaló.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html#14-diagrama-2))

## Causas que no son del técnico

Cuando el ranking del capítulo 13 muestra a un técnico arriba, la tentación es pensar que el problema es él. El análisis de causa raíz enseña otra cosa: en el trabajo de campo, **una buena parte de las reincidencias no son del técnico**. Las más comunes son de tres tipos, y cada una deja una huella distinta en los datos.

**Un modelo de equipo defectuoso.** Un lote de ONT con una fuente de alimentación que se recalienta, un firmware que se cuelga a las dos semanas, un conector interno que se suelta. La huella: la reincidencia se concentra en un modelo (o en un rango de números de serie), aparece con técnicos distintos y en zonas distintas, y la causa de cierre suele ser «equipo» o «sin falla encontrada» (el técnico reinicia, funciona, se va, y vuelve a fallar). Se corrige con el fabricante: un reclamo por lote, un **RMA** (*Return Merchandise Authorization*, autorización de devolución de mercadería) como el del [capítulo 12](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html) o un firmware nuevo, que se aplica a distancia desde el **ACS** (*Auto Configuration Server*, servidor de autoconfiguración) (en [Gestión remota de equipos](https://aaramirez.github.io/gestion-remota-de-equipos/temario.html)).

**Un lugar con problemas.** Una caja de manzana con la tapa rota que junta agua, un poste donde el cable roza con un árbol, un edificio con la acometida en un ducto inundable. La huella: la reincidencia se concentra en una caja o en un tramo, con técnicos distintos, modelos distintos y causa «sin luz» o «potencia baja». La planta es responsabilidad de quien la mantiene: se corrige con una orden de **mantenimiento preventivo** (*preventive maintenance*) sobre la caja, que el [capítulo 2](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html) describe como una orden sin cliente que llama.

**Un paso que falta en el método.** Un checklist que no pide limpiar el conector, una validación que deja cerrar sin medir en la roseta, una capacitación que nunca explicó cómo se fija la acometida en la fachada. La huella: la reincidencia aparece en muchos técnicos a la vez (sobre todo en los nuevos), en todos los modelos y zonas, con una causa de la familia «instalación». Se corrige cambiando el método: el checklist de la app del [capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html), una validación del cierre del [capítulo 10](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html), un módulo de capacitación.

| Huella en los datos | Causa probable | Quién la corrige |
|---|---|---|
| Un modelo o un rango de series, con técnicos y zonas distintos | Equipo | Compras, fabricante, ingeniería de equipos |
| Una caja o un tramo, con técnicos y modelos distintos | Lugar (planta) | Mantenimiento de planta externa |
| Muchos técnicos, sobre todo nuevos, causa «instalación» | Método o capacitación | Calidad, procesos, capacitación |
| Un técnico, en todas las zonas y modelos, causa «instalación» | Persona | Supervisión y capacitación individual |

La última fila es la única que apunta a una persona, y aparece cuando las otras tres se descartaron. Por eso el orden del análisis importa: primero el equipo y el lugar, después el método y, al final, la persona.

*Diagrama: **Tres huellas en los datos.** Tres pequeñas matrices lado a lado, cada una con los técnicos en las filas y las columnas según el corte: por modelo de ONT, por caja de la manzana y por técnico. Los cuadros más oscuros tienen más reincidencias. En la primera, una columna entera oscura (un modelo, todos los técnicos): huella de equipo. En la segunda, una columna oscura en una sola caja: huella de lugar. En la tercera, una fila oscura (un técnico, todas las cajas y modelos): huella de persona. Debajo de cada matriz, quién la corrige.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html#14-diagrama-3))

### Práctica (en la terminal): Arma el Pareto de causas y crúzalo con el modelo y la caja

Con el código de ejemplo del curso vas a tomar las visitas repetidas de octubre y noviembre en Las Acacias, ordenarlas en un Pareto de causas y cruzarlas con el modelo de ONT, la caja de la manzana y el técnico de la primera visita. Necesitas Python 3.11 o más nuevo y el proyecto `fsm-ejemplo` instalado como dice su `README.md`. Los comandos van desde la carpeta `fsm-ejemplo`, con el entorno virtual activado.

```
python -m cap14.pareto
```

El script usa la definición del capítulo 13 con una ventana de 30 días y exclusiones (avería masiva y casa del cliente), y toma como base los dos meses para tener más casos. El Pareto en sí son tres líneas de `pandas`:

```
t = visitas.codigo_causa_vuelve.value_counts().rename("visitas").to_frame()
t["%"] = (100 * t.visitas / t.visitas.sum()).round(1)
t["% acumulado"] = t["%"].cumsum().round(1)
```

1. Mira el Pareto de causas y la columna «de quién es»: cuántas causas explican la mitad de las visitas repetidas.
2. En la tabla por modelo, compara las reincidencias con cuántas ONT de cada modelo hay en la calle: contar no alcanza, hay que dividir.
3. Mira las cinco cajas con más visitas repetidas y su causa más común.
4. Lee los dos cruces del final: causa contra modelo y causa contra técnico de la primera visita.

**Qué observar:** de 476 órdenes completadas, 61 volvieron dentro de 30 días. La primera causa es `EQUIPO-ONT-FALLA`, con 21 (34,4 %), y es de un equipo: 14 de esas 21 son del modelo C-120, que tiene 21,9 fallas de equipo por cada 100 ONT en la calle, contra 5,6 del B-310 y 1,9 del A-210. La segunda, `RED-NAP-HUMEDAD`, con 18, es de un lugar: las 18 están en la caja `NAP-ACA-22`. Entre las dos explican el 63,9 % de las vueltas. Recién la tercera, `INST-CONECTOR-SUCIO` (14), apunta a una persona: 13 de las 14 son de instalaciones o reparaciones de Hugo. Es el orden de análisis del capítulo: equipo y lugar primero, persona al final. Fíjate también en que el A-210 tiene más reincidencias en número (28) solo porque hay muchas más en la calle.

## El pago a contratistas: baremo por tipo de orden, bonos por calidad y descuentos por reincidencia y garantía

Fibra Ejemplo trabaja con cuadrillas propias (las de Jorge, Marta y Raúl) y con un contratista, Cuadrillas del Valle, que tiene dos cuadrillas en Las Acacias y los barrios vecinos de la central Norte. Al contratista no se le paga un sueldo sino por trabajo hecho, y la reincidencia entra en esa cuenta. El cálculo mensual se llama **liquidación** (*settlement*), y tiene tres partes.

**El baremo** (*rate card*, tarifario). Una tabla con el precio de cada tipo de orden completada: tanto por instalación, tanto por reparación, tanto por retiro, tanto por traslado. Puede tener recargos (zona lejana, trabajo en altura, fin de semana) y conceptos aparte para los materiales que pone el contratista. El baremo paga **volumen**: más órdenes, más pago.

**Los bonos por calidad** (*quality bonus*). Un porcentaje extra si el contratista cumple metas de calidad en el mes: reincidencia por debajo de un umbral, puntaje de auditoría alto (capítulo 11), cumplimiento de cita. Pagan **hacer bien**.

**Los descuentos** (*penalties*, penalidades). Restan por lo que salió mal:

- **Por reincidencia**: cada orden de origen que reincidió, según la definición publicada, descuenta un monto; a menudo, el valor de la orden de origen entera («no pagamos dos veces el mismo trabajo») o una parte.
- **Por garantía de mano de obra**: la visita de garantía que hizo falta por un trabajo mal hecho del contratista se le cobra a él, como decide el capítulo 12.
- **Por auditoría**: las órdenes que la auditoría rechazó y hubo que corregir.

La cuenta del mes queda así: **pago = baremo × órdenes completadas + bonos − descuentos**. En la factura del contratista, cada línea va con su número de orden, para que el contratista pueda revisar una por una las que le descontaron y reclamar las que crea mal atribuidas. Esa transparencia no es un favor: es lo que hace que el contratista acepte el sistema y que los reclamos se resuelvan con datos.

*Diagrama: **De las órdenes cerradas a la liquidación del contratista.** Seis participantes: el FSM, el cálculo de reincidencia, la auditoría, la liquidación, el contratista y el ERP. ① A fin de mes, el FSM entrega las órdenes completadas por Cuadrillas del Valle, con su tipo. ② La liquidación las valoriza con el baremo. ③ El cálculo de reincidencia, ya maduro para el mes anterior, entrega las órdenes de origen que reincidieron, con la definición publicada. ④ La auditoría entrega las órdenes rechazadas y el puntaje del mes. ⑤ La liquidación suma bonos y resta descuentos, y manda el detalle orden por orden al contratista. ⑥ El contratista revisa y reclama las que considera mal atribuidas. ⑦ La liquidación aprobada pasa al ERP como cuenta por pagar. A la derecha, en qué día del mes ocurre cada fase.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html#14-diagrama-4))

El pago sale del **FSM** (*Field Service Management*, gestión del servicio en campo) pero se paga en otro sistema: la cuenta por pagar, la factura del contratista y el asiento contable viven en el **ERP** (*Enterprise Resource Planning*, planificación de recursos de la empresa), a fondo en el curso [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html). El FSM entrega las órdenes, las reincidencias y el detalle; el ERP paga.

Un punto que se olvida: **la reincidencia de un mes se conoce un mes después**. Con una ventana de 15 días, las reparaciones cerradas el día 30 terminan su ventana a mediados del mes siguiente. Por eso los contratos suelen liquidar el baremo del mes y aplicar los descuentos por reincidencia en la liquidación siguiente, con la ventana madura.

Ahora arma tú la liquidación. Mira sobre todo lo que pasa en los extremos del descuento.

> **Laboratorio interactivo: Liquidación del contratista**
>
> Arma el pago mensual de Cuadrillas del Valle: el baremo de cada tipo de orden, el bono por calidad y el descuento por cada reincidencia y cada garantía. Después mueve el descuento de muy bajo a muy alto y mira cómo cambia la conducta del contratista: cuántas reincidencias tiene de verdad, cuántas declara y cuántas esconde con el código de cierre.
>
> Volumen de noviembre de Cuadrillas del Valle en el código de ejemplo (Hugo y Ramón): 37 instalaciones y traslados, 32 reparaciones y garantías, 6 retiros a US$ 7 y 13 órdenes de otros tipos a US$ 10, más 5 visitas de garantía de mano de obra que se le cobran al precio de una reparación. La conducta es un modelo simple, no un dato: con un descuento mayor el contratista trabaja algo mejor, pero si el descuento supera lo que vale la orden, le conviene esconder la vuelta.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html#14-lab-2

## Cuando la reincidencia se juega con el código de cierre

Toda medida que se usa para pagar se vuelve un objetivo, y todo objetivo invita a mover la medida en lugar de mejorar el trabajo. Con la reincidencia hay maneras conocidas de hacerlo, y casi todas pasan por el **código de cierre** (qué pasó con la orden) o el **código de causa** (qué tenía la falla) que el técnico elige al terminar.

- **Cambiar la causa de la segunda visita.** Si la regla cuenta solo la misma causa, la vuelta por el mismo conector se cierra como «equipo» o «Wi-Fi»: no cuenta.
- **Culpar al cliente.** Si «daño del cliente» excluye, todo termina en «daño del cliente».
- **No cerrar la primera.** Si una orden pendiente no es origen de reincidencia, se deja pendiente en lugar de resuelta, y la segunda visita pasa por continuación.
- **Resolver sin orden.** El técnico vuelve a la casa por su cuenta, «de pasada», sin que nadie cree una orden. La reincidencia desaparece de los datos, pero no de la casa.
- **Elegir a qué casas ir.** Si el contratista puede rechazar órdenes, rechaza las casas que reinciden.

Ninguna de estas maniobras es exclusiva de los contratistas: también pasa con cuadrillas propias si el bono depende del número. Y ninguna se arregla con un sermón; se arregla con el diseño.

**Señales en los datos.** Una tasa de misma causa que cae mientras la de cualquier causa sigue igual; un salto de «daño del cliente» en un contratista; órdenes pendientes que nunca se cierran; llamadas de clientes que dicen «el técnico ya vino» sin orden en el FSM. El FSM puede vigilar estas señales con reglas simples, mes a mes.

**Contrapesos.** Que la causa la valide otro (la foto obligatoria del capítulo 10, la auditoría del capítulo 11); que la regla de reincidencia no dependa solo del código que pone el mismo técnico (por ejemplo, contar cualquier causa salvo exclusiones con evidencia); que el descuento sea proporcionado, para que esconder no compense el riesgo; y que el contratista no pueda rechazar órdenes por la casa.

> **Un caso real.** Un operador FTTH de la región introdujo un descuento fuerte por cada reincidencia «misma causa» de sus contratistas. En dos meses, la reincidencia declarada bajó a la mitad y la gerencia lo celebró. Pero el call center veía lo contrario: más llamadas de clientes que reclamaban por segunda vez. Al cruzar los datos, el área de calidad encontró que la causa «configuración del Wi-Fi» se había triplicado en las segundas visitas, justo la causa que no contaba como «misma» después de una reparación de fibra. La corrección fue doble: contar cualquier causa salvo las exclusiones con foto, y bajar el descuento a un monto que se pudiera aceptar. La reincidencia declarada subió, y la real, por primera vez, empezó a bajar.

## Capacitar con datos

Cuando el análisis sí apunta a personas, la respuesta no debería ser el descuento sino la **capacitación** (*training*), y los mismos datos dicen qué enseñar a quién. El FSM sabe, por cada técnico, qué causas aparecen en sus reincidencias, en qué tipos de orden y con qué mediciones.

Dos ejemplos de Las Acacias muestran la diferencia:

- **El técnico que falla en conectorización**, como Hugo, de Cuadrillas del Valle, en los datos del curso. Sus reincidencias son casi todas de causa `INST-CONECTOR-SUCIO`, y vuelven a los pocos días. Sus potencias de cierre están cerca del umbral de −24 dBm, aunque lo pasan. Lo que necesita es práctica de empalme y de conectores con un instructor, y que la app le muestre la potencia esperada de cada casa (entre −21,2 y −21,6 dBm en Las Acacias) para que sepa que −23,8 es un trabajo mal terminado aunque pase.
- **La técnica que falla en la configuración del Wi-Fi**, como Lorena. Sus reincidencias son de causa `INST-WIFI-CONFIG`, en instalaciones, y llegan tarde, entre una y cuatro semanas después (por eso casi no aparecen con la ventana de 7 días); y las mediciones de velocidad de cierre las hizo por Wi-Fi y no por cable. Lo que necesita es otra cosa: cómo medir la velocidad bien (capítulo 8), cómo elegir el canal y dónde ubicar el equipo, y usar el ACS para revisar la configuración antes de irse.

Mandar a los dos al mismo curso general es perder el tiempo de ambos. Con los datos, cada uno recibe lo que le falta, y la medida del éxito es concreta: que esa causa baje en sus reincidencias de los dos meses siguientes. Muchas plataformas del mercado, como Salesforce Field Service o ServiceNow Field Service Management, permiten ligar habilidades y certificaciones al perfil del técnico; el FSM puede así dejar de asignarle un tipo de orden hasta que complete el módulo, como vimos en el despacho del [capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html).

## Cerrar el lazo: cambio de procedimiento, de material o de proveedor, y medir si funcionó

Encontrar la causa no sirve si no se corrige, y corregir no sirve si no se comprueba. El ciclo que lo ordena se conoce como **PDCA** (*Plan, Do, Check, Act*: planificar, hacer, verificar, actuar), o ciclo de Deming, por el estadístico estadounidense que lo difundió:

1. **Planificar.** Con la causa raíz en la mano, elegir el cambio y decir de antemano qué se espera: «agregar la foto del puerto de la caja al checklist debería bajar las fallas tempranas por agua de un 3 % a menos del 1 % en dos meses».
2. **Hacer.** Aplicar el cambio, si se puede, primero en una parte: una zona, un contratista, un lote.
3. **Verificar.** Medir con la misma definición de antes, en la parte que cambió y en otra que no cambió, para saber si la mejora fue del cambio o de otra cosa (el verano, menos lluvia, menos instalaciones).
4. **Actuar.** Si funcionó, extenderlo a todos y escribirlo en el procedimiento. Si no, volver al análisis.

*Diagrama: **El lazo que se cierra.** Un círculo con cuatro sectores: planificar, hacer, verificar y actuar. En el centro, la reincidencia del mes. Alrededor, el ejemplo de la caja que junta agua: planificar («foto del puerto de la caja en el checklist y cambio de tapas del lote; meta: fallas por agua por debajo del 1 %»), hacer («primero en las manzanas 9 a 16»), verificar («antes y después, contra las manzanas 1 a 8, que no cambiaron») y actuar («se extiende a todo el barrio y se escribe en el procedimiento»). A la derecha, una pequeña gráfica de la tasa de fallas por agua en las dos mitades del barrio, antes y después del cambio.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html#14-diagrama-5))

Los cambios que salen de un análisis de causa raíz son de tres clases:

- **De procedimiento**: un paso nuevo en el checklist, una validación en el cierre, un orden distinto de los pasos, una regla de despacho (por ejemplo, que las casas crónicas vayan a un técnico senior).
- **De material**: otro conector, otra tapa, otro latiguillo, otro limpiador; o cambiar el lote completo.
- **De proveedor**: otro modelo de ONT, otro fabricante de cajas, otro contratista. Es el cambio más caro y el último recurso, y se decide con datos de varios meses, no de una semana.

Cada cambio se registra con su fecha. Así, cuando la reincidencia baje o suba seis meses después, se puede ver qué cambió ese mes. Un tablero que muestra la tasa con marcas en los días de cada cambio cuenta la historia de la mejora mejor que cualquier informe.

> **En la práctica.** Si trabajas en supervisión o en calidad, lleva a la reunión de causa raíz el Pareto, no el ranking: el ranking pone a la gente a la defensiva y el Pareto pone a todos a mirar el mismo problema. Si trabajas en compras, pide al área de campo la reincidencia por modelo de equipo antes de renovar un contrato con un fabricante. Si trabajas en finanzas, revisa que la liquidación de cada contratista venga con el detalle orden por orden y con la definición de reincidencia que se aplicó. Y si eres técnico, la mejor defensa ante una reincidencia que no es tuya es una buena foto y un código de causa bien puesto.

Leonor llevó a la reunión tres diapositivas: el Pareto con sus tres primeras causas, que resultaron ser un equipo (la ONT C-120), un lugar (la caja `NAP-ACA-22`, que Ernesto cambió el 24 de noviembre) y una persona (los conectores de Hugo), la liquidación de Cuadrillas del Valle con el detalle de cada descuento, y dos cambios con su meta y su fecha de verificación. Nadie preguntó «¿quién tiene la culpa?». La pregunta fue «¿cuándo sabremos si funcionó?».

Lo que te llevas: **una reincidencia no es una culpa sino una pista: se sigue hasta la causa, y el pago y la capacitación premian arreglar, no esconder.**

### Pruébate

- **¿Qué diferencia hay entre la causa inmediata y la causa raíz de una reincidencia?**
  Respuesta: La inmediata es lo que falló en la casa (un conector con agua); la raíz es lo que, si se corrige, evita que se repita en otras casas (la tapa suelta del lote de cajas, el checklist sin la foto del puerto).
- **¿Qué dice la línea acumulada de un diagrama de Pareto?**
  Respuesta: Qué porcentaje de los casos explican, juntas, las causas de la izquierda hasta ese punto; sirve para ver cuántas causas hay que atacar para cubrir la mitad o el 80 % de las reincidencias.
- **En los cinco porqués, ¿qué se hace si la respuesta es «el técnico se equivocó»?**
  Respuesta: Se pregunta uno más: por qué fue posible equivocarse y qué lo habría evitado (un paso del checklist, una validación, un material, una capacitación).
- **La reincidencia se concentra en un modelo de ONT, con técnicos y zonas distintos. ¿Qué causa es probable y quién la corrige?**
  Respuesta: Una causa de equipo; la corrigen compras e ingeniería con el fabricante (reclamo por lote, RMA o firmware nuevo), no la supervisión de técnicos.
- **¿Cuáles son las tres partes de la liquidación de un contratista?**
  Respuesta: El baremo por tipo de orden completada, los bonos por calidad y los descuentos por reincidencia, garantía y auditoría.
- **¿Por qué un descuento por reincidencia demasiado alto puede hacer que la reincidencia real suba?**
  Respuesta: Porque esconder la falla (cambiar el código de causa, culpar al cliente, volver sin orden) pasa a convenir más que arreglarla, y la empresa pierde la información que necesita para encontrar la causa.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la ley de Goodhart y qué otros ejemplos hay de medidas que dejan de servir cuando se usan como meta?
   Pista: busca «ley de Goodhart ejemplos».
2. ¿Qué es un análisis de modo y efecto de falla (AMFE) y en qué se diferencia de los cinco porqués?
   Pista: busca «AMFE FMEA número de prioridad de riesgo».
3. ¿Qué es el método de diferencias en diferencias y cómo ayuda a saber si un cambio aplicado en una zona funcionó?
   Pista: busca «diferencias en diferencias evaluación de impacto».
4. ¿Qué significan los grados de protección IP (por ejemplo, IP65 o IP68) de una caja de exteriores?
   Pista: busca «norma IEC 60529 grados IP».
5. ¿Qué es Six Sigma y qué relación tiene su ciclo DMAIC con el ciclo PDCA?
   Pista: busca «DMAIC vs PDCA».

### Para saber más

- [Diagrama de Ishikawa (Wikipedia en español)](https://es.wikipedia.org/wiki/Diagrama_de_Ishikawa) · lectura
- [Diagrama de Pareto (Wikipedia en español)](https://es.wikipedia.org/wiki/Diagrama_de_Pareto) · lectura
- [Círculo de Deming o PDCA (Wikipedia en español)](https://es.wikipedia.org/wiki/C%C3%ADrculo_de_Deming) · lectura
- [Fuerza de campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
