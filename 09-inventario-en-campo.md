---
titulo: "El inventario en campo: la camioneta, los seriales y lo que vuelve"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 09 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# El inventario en campo: la camioneta, los seriales y lo que vuelve

*Cada técnico maneja una pequeña bodega con ruedas. Este capítulo sigue a la ONT y al metro de cable desde la carga de la mañana hasta la casa del cliente, y a la ONT retirada de vuelta, para que cada serial tenga siempre un lugar conocido.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html.

Último viernes del mes, seis de la tarde, en la bodega de la central Norte de Fibra Ejemplo. Jorge estaciona la camioneta, abre las puertas de atrás y vacía los estantes sobre una mesa larga. Leonor, la supervisora de campo, tiene en la mano una tableta con la lista de lo que el sistema dice que Jorge debería tener: seis ONT con sus números de serie, 214 metros de cable de acometida, 31 conectores, nueve rosetas.

Leonor escanea las cajas una por una. Cinco ONT coinciden. La sexta no: el sistema espera la `EJMP0002E531` y en la mesa hay una `EJMP0002E351`. Las dos series se parecen tanto que Jorge tarda un momento en ver la diferencia. Es la casa 231 otra vez: la orden de instalación llegó con la serie `E351`, Jorge instaló la `E531` que tenía a mano y la app aceptó la serie de la orden. La oficina de altas corrigió la OLT esa misma mañana, como cuenta el curso de ONT, pero nadie corrigió el movimiento de stock. Durante tres semanas, el sistema creyó que la `E531` paseaba en la camioneta y que la `E351` estaba colgada en una pared.

Este capítulo cuenta cómo un FSM lleva el inventario que viaja con los técnicos: qué hay en cada camioneta, qué se descuenta en cada orden, qué vuelve de las casas y cómo se encuentra el serial que nadie sabe dónde está.

## El maletín del médico a domicilio

> **Imagínalo así.** Piensa en un médico que hace visitas a domicilio. Sale de la clínica con un maletín: jeringas, vendas, un par de medicamentos con número de lote. En cada casa usa algo y lo anota en la ficha del paciente: «vacuna lote 4471, una dosis». Al volver, repone lo que gastó para que el maletín esté completo mañana. Y si un día se lleva de vuelta un frasco que el paciente no usó, también lo anota, porque un medicamento con lote no puede desaparecer sin que nadie sepa dónde fue.

La camioneta del técnico es ese maletín. Jorge sale cada mañana con equipos y materiales, usa una parte en cada casa, recupera equipos viejos y repone al final del día o de la semana. El **inventario en campo** (*field inventory*) es el registro de todo eso: qué lleva cada técnico, qué deja en cada orden y qué trae de vuelta.

La analogía tiene un límite útil. El médico no decide cuánto cuesta la vacuna ni la compra: eso lo hace la farmacia de la clínica. Con el técnico pasa lo mismo: el FSM sabe dónde está cada cosa y quién la usó; cuánto vale y a quién se le compró lo sabe otro sistema, el ERP, como se verá más adelante.

## La camioneta como bodega

Para el sistema, una camioneta es una **ubicación** (*location*) más del inventario, igual que la bodega central. Se llama **bodega móvil** o **stock de camioneta** (*van stock*, *truck stock*). Cada técnico tiene la suya, y todo lo que entra o sale de ella queda registrado con un **movimiento** (*stock movement*): de dónde salió, a dónde fue, cuánto, cuándo y con qué documento.

En Fibra Ejemplo hay cuatro tipos de ubicación:

- **La bodega central** de la central Norte, donde llega lo que compra el operador.
- **La bodega del contratista.** Cuadrillas del Valle, la empresa que pone dos cuadrillas en Las Acacias, recibe equipos de Fibra Ejemplo en **consignación** (*consignment*): los guarda y los instala, pero siguen siendo del operador hasta que quedan en una casa. Por eso el sistema los sigue igual que a los de las camionetas propias.
- **Las camionetas**, una por técnico o por cuadrilla: la de cada técnico propio (Jorge, Marta, Raúl y los demás) y las de las dos cuadrillas de Cuadrillas del Valle.
- **Las casas de los clientes.** Una ONT instalada en la casa 214 está «en la ubicación casa 214», con el número de servicio de Carmen.

A esas cuatro se suman dos ubicaciones de paso, que son las que más se olvidan: **por devolver** (el equipo retirado que todavía viaja en la camioneta de Raúl) y **en taller o con el fabricante** (el que se prueba, se reacondiciona o vuelve en garantía).

*Diagrama: **Dónde puede estar un serial.** Siete ubicaciones unidas por flechas, cada una con el documento que mueve el equipo de una a otra. De izquierda a derecha, el camino de ida: bodega central, bodega del contratista (en consignación), camioneta del técnico y casa del cliente, con la guía de carga y el cierre de la orden como documentos. Abajo, el camino de vuelta: la orden de retiro lleva el equipo a «por devolver» en la camioneta, la entrega en bodega lo pasa al taller, y del taller salen tres flechas: reacondicionado de vuelta a la bodega, garantía hacia el fabricante (RMA) y descarte. En el centro, la regla del capítulo: en cada momento, un serial está en una sola ubicación.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html#09-diagrama-1))

Que la camioneta sea una ubicación tiene una consecuencia práctica: **el despacho puede mirar el stock antes de asignar.** Si mañana Jorge tiene cinco instalaciones y solo lleva tres ONT, el sistema lo avisa hoy, no cuando Jorge está frente a la cuarta casa. Muchos FSM del mercado, como Salesforce Field Service o Dynamics 365 Field Service, tratan el vehículo como un almacén más y cruzan su stock con los materiales previstos de cada orden; en el código abierto, el módulo de servicio en campo de la OCA para Odoo apoya el stock en el módulo de inventario de Odoo, con una ubicación por vehículo.

### Por técnico y por contratista

El stock se puede asignar a una persona o a una cuadrilla. Fibra Ejemplo asigna cada camioneta propia a un técnico con nombre, porque así sabe a quién preguntar cuando falta algo. Con el contratista es distinto: Cuadrillas del Valle tiene un responsable de bodega que firma la recepción de los equipos, y el operador le exige un registro por cuadrilla. El contrato dice que lo que falte en un conteo se le descuenta al contratista al precio de reposición; el capítulo [Causa raíz y contratistas](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html) muestra cómo entra eso en la liquidación mensual.

## Equipos con serial y materiales a granel

No todo lo que lleva la camioneta se sigue igual. Hay dos clases, y la diferencia ordena todo el resto del capítulo.

Los **equipos serializados** (*serialized items*) tienen un **número de serie** (*serial number*) único y se siguen uno por uno. La ONT es el caso principal: además de costar dinero, la red la reconoce por su serie, como explica el curso de [ONT](https://aaramirez.github.io/ont/temario.html). También son serializados el router o el punto de malla Wi-Fi, el decodificador de TV y el adaptador de voz. De cada uno se sabe exactamente dónde está.

Los **materiales a granel** (*bulk materials*, también *non-serialized*) se cuentan por cantidad: metros de cable de acometida, conectores, rosetas, latiguillos, grapas, cinta. De ellos se sabe cuántos hay en cada ubicación, no cuál es cuál. Nadie pregunta dónde está el conector número 4.812.

|  | Equipos serializados | Materiales a granel |
|---|---|---|
| Ejemplos | ONT, router de malla, decodificador | Cable de acometida, conectores, rosetas, grapas |
| Se cuentan | Uno por uno, por serie | Por cantidad: metros, unidades, rollos |
| Se registra en la orden | El serial instalado y el retirado | La cantidad consumida |
| Se lee con | Escáner de código de barras o QR | Lo declara el técnico, a veces con un tope |
| Qué duele perder | Cada unidad (vale decenas de dólares y la red la conoce) | El total del mes |
| Diferencia típica | El serial cruzado o desconocido | El consumo inflado o no declarado |

Entre los dos hay una zona gris: los **materiales con lote** (*lot-controlled*), como un rollo de fibra cuyo fabricante tiene un número de lote. No se siguen por unidad, pero si un lote sale defectuoso hay que saber a qué casas fue. Fibra Ejemplo, como muchos operadores, solo sigue por lote el cable de acometida.

Cada material tiene además una **unidad de medida** (*unit of measure*). Parece un detalle hasta que el cable se compra en bobinas de 1.000 metros, se carga en la camioneta en rollos de 300 y se consume en metros. Si el sistema confunde las unidades, el conteo del mes da diferencias que no son pérdidas sino aritmética.

## Consumo en la orden: lo que deja cada visita

El momento en que el inventario se mueve es el **cierre de la orden** (capítulo [Cierre y códigos](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html)). Al cerrar, el técnico registra en la app tres tipos de dato de inventario:

1. **El serial instalado**: la ONT que quedó en la casa. Se lee con la cámara del teléfono, desde el código de barras de la etiqueta, como se vio en [Medir y activar](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html).
2. **El serial retirado**, si lo hay: la ONT vieja de una reparación con cambio de equipo, o la de un retiro.
3. **Los materiales consumidos**: 85 metros de acometida, dos conectores, una roseta, veinte grapas.

Con esos datos, el FSM genera los movimientos: la ONT pasa de «camioneta de Jorge» a «casa 214», la retirada pasa de «casa 214» a «por devolver en la camioneta de Jorge», y los 85 metros se restan del stock de la camioneta. Después avisa al resto: el inventario de red del OSS necesita saber qué serie quedó conectada a qué puerto, y el ERP necesita saber qué se consumió para valorizarlo.

*Diagrama: **El cierre de una instalación mueve el inventario.** Cuatro participantes de izquierda a derecha: la app del técnico, el FSM, el inventario de red del OSS y el ERP; el tiempo corre hacia abajo. ① La app manda el cierre con el serial escaneado, los metros y los materiales. ② El FSM comprueba que ese serial esté en la camioneta de Jorge; si no está, rechaza el cierre y la app lo muestra. ③ El FSM registra los movimientos: la ONT pasa de la camioneta a la casa y el material se descuenta. ④ El FSM publica el evento de cierre y el OSS anota la serie en el puerto de la caja. ⑤ Al final del día, el FSM manda al ERP el consumo agrupado por técnico y por material. A la derecha, qué responde cada paso: «dónde está» (FSM), «qué está conectado» (OSS) y «cuánto vale» (ERP).* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html#09-diagrama-2))

La validación del paso ② atrapa la mayoría de los seriales mal tecleados. **Si el serial que se instala no está en la camioneta del técnico, algo anda mal**: o se tecleó mal, o el equipo vino de otra camioneta sin registrar el traspaso, o es un equipo que nadie cargó. En los tres casos conviene saberlo en la casa, con el técnico ahí, y no un mes después en la mesa de la bodega.

En la casa 231, sin embargo, no habría bastado: las dos ONT, la `E351` y la `E531`, viajaban en la camioneta de Jorge, así que la serie equivocada también «estaba en la camioneta». Para ese caso hace falta la segunda validación, comparar con lo que ve la OLT en el puerto, que cuenta el curso de OSS ([Fuerza de campo](https://aaramirez.github.io/oss/09-fuerza-de-campo.html)). Juntas, cierran casi todas las puertas al serial cruzado.

Con los materiales a granel la validación es más blanda, porque no hay un serial que comparar. Lo habitual es poner **topes por tipo de orden**: una instalación en Las Acacias usa entre 40 y 200 metros de acometida (la casa más lejana de su caja tiene unos 200 metros de acometida), así que un cierre con 450 metros pide una justificación. El tope no prueba nada, pero hace visible lo raro.

Ahora hazlo tú. La camioneta de Jorge tiene seis ONT y material para la semana. Cierra cinco órdenes y mira cómo cambia su stock.

> **Laboratorio interactivo: La camioneta de un técnico**
>
> Cierra las cinco órdenes del día de Jorge, una por una. Para cada una, elige cómo registra el técnico el cierre: bien, olvidando el serial, con dos dígitos invertidos o sin declarar los metros. Mira cómo cambia el stock que cree el sistema y el que de verdad hay en la camioneta, y dónde aparece cada diferencia cuando se hace el conteo.
>
> Las series que empiezan por EJMP0009 y las órdenes OT-612xx son de ejemplo. La camioneta sale con seis ONT, 400 m de acometida, 30 conectores y 8 rosetas.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html#09-lab-1

Fíjate en una cosa del laboratorio: un error de registro nunca desaparece. Se muda. El serial instalado que nadie registró aparece como un faltante en la camioneta (el sistema cree que la ONT sigue ahí); el retirado sin registrar, como un sobrante; el serial cruzado aparece como dos diferencias que se espejan, un faltante y un sobrante; los metros no declarados aparecen como un faltante de cable que nadie puede explicar. El conteo no dice qué pasó, pero dice dónde buscar.

## Retiro y recuperación: lo que vuelve

El inventario en campo no termina cuando la ONT llega a la casa. Algún día vuelve: porque se dañó y se cambia, porque el cliente se da de baja o porque se muda (como Carmen, que un año después se muda a Los Pinos). Esa vuelta empieza con una **orden de retiro** (*pickup order*, *equipment recovery*), la orden que el cliente no pidió: el operador manda a alguien a buscar lo que es suyo. En Fibra Ejemplo, los retiros los hace Raúl, que solo atiende reparaciones y retiros.

Al retirar, Raúl registra en la app tres cosas:

- **El serial retirado**, escaneado. Si la etiqueta está borrada, la app ofrece leer la serie desde la OLT, porque la última vez que la ONT se conectó dejó su serie registrada en el puerto.
- **El estado aparente**: «completa con su fuente», «sin fuente», «golpeada», «no entregada». Raúl no prueba el equipo; solo dice lo que ve.
- **Los accesorios**: la fuente de alimentación, el latiguillo, el decodificador si había TV.

La ONT retirada pasa a la ubicación **por devolver** de la camioneta de Raúl. Ahí empieza un plazo: Fibra Ejemplo pide que todo equipo retirado llegue a la bodega en siete días. En la bodega se recibe con su serial, y la ubicación cambia a **en taller**, donde se borra, se prueba y se clasifica: vuelve al stock como **reacondicionada** (*refurbished*), va al fabricante por **garantía** o se **descarta**. Lo que pasa dentro del taller lo cuenta el curso de ONT en [La vida de una ONT](https://aaramirez.github.io/ont/12-ciclo-de-vida-de-la-ont.html); la garantía y el reclamo al fabricante son el tema del capítulo [Garantías y RMA](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html).

¿Por qué tanto cuidado con un equipo viejo? Por tres razones. Una ONT reacondicionada cuesta una fracción de una nueva. Un equipo que no vuelve sigue figurando a nombre del cliente que se fue y, si nadie lo cierra, el inventario de la red termina lleno de fantasmas. Y una ONT perdida con su serie todavía autorizada en la OLT es un riesgo: alguien podría conectarla en otra casa. Por eso, en cuanto se registra el retiro, el FSM avisa al OSS para que la serie se desautorice.

No todos los retiros terminan con el equipo en la mano. El cliente no está, no lo encuentra o se niega a entregarlo. Cada intento fallido es una visita pagada sin nada a cambio, y llega un punto en que conviene dejar de ir: muchos operadores pasan a pedir la devolución en una tienda o en un punto de entrega, y cobran un cargo por equipo no devuelto, que decide y comunica el CRM ([Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html)).

Sigue cien ONT de bajas de Las Acacias y mira cuántas vuelven de verdad.

> **Laboratorio interactivo: Recuperación de equipos**
>
> Cien clientes de Las Acacias se dieron de baja. Mueve cuántas visitas de retiro se intentan, la tasa de ausencia, cuántos clientes entregan el equipo, cuántos días tarda el técnico en devolverlo a la bodega y cuántas ONT pasan las pruebas del taller. Mira cuántas vuelven al stock, cuántas van al fabricante, cuántas se pierden y cuánto vale lo que se pierde.
>
> Valores de ejemplo: ONT nueva US$ 40, reacondicionar US$ 6, el fabricante repone en garantía el 40 % de las que fallan. Cada día en la camioneta suma un 0,4 % de probabilidad de que el equipo se pierda o se golpee.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html#09-lab-2

## Reponer la camioneta: mínimos, pedidos y conteos

Una camioneta vacía es una visita fallida; una camioneta llena de más es dinero parado y equipos que se golpean. Entre las dos, el FSM mantiene el stock de cada camioneta con tres herramientas.

**Mínimos y máximos.** Para cada material y cada camioneta se fija un **stock mínimo** (*reorder point*, punto de pedido), debajo del cual hay que reponer, y un **stock máximo** (*max level*), hasta donde se repone. Para Jorge, que hace unas cuatro instalaciones por día, Fibra Ejemplo fijó un mínimo de 3 ONT y un máximo de 8; para el cable, un mínimo de 150 metros y un máximo de 600. Los valores salen de cuánto consume cada técnico por día y de cada cuánto puede pasar por la bodega.

**Pedidos de reposición.** Cuando un material cae bajo el mínimo, el sistema arma solo un **pedido de reposición** (*replenishment request*) hasta el máximo. La bodega lo prepara de noche y Jorge lo recoge en la mañana, o se lo lleva un vehículo de reparto si la zona está lejos. El pedido es un traspaso entre ubicaciones de la misma empresa: no hay compra, por eso todavía no entra el ERP.

**Conteos.** Por bien que se registre todo, el stock teórico y el físico se separan. La forma de alinearlos es contar. Hay dos estilos:

- El **conteo total** (*full count*): se vacía la camioneta y se cuenta todo, como en la escena del principio. Es exacto, pero detiene al técnico una hora.
- El **conteo cíclico** (*cycle count*): cada día se cuenta solo una parte, por ejemplo las ONT de una camioneta distinta, de modo que en un mes se cuenta todo sin detener a nadie. Los equipos serializados se cuentan más seguido que los materiales a granel, porque cada unidad duele.

*Diagrama: **El stock de ONT de la camioneta de Jorge en dos semanas.** El eje horizontal son los diez días hábiles; el vertical, cuántas ONT lleva. La línea baja cada día con las instalaciones y sube de golpe con cada reposición. Dos líneas horizontales marcan el mínimo (3) y el máximo (8). Cuando la línea toca el mínimo, se genera el pedido y la reposición llega a la mañana siguiente. El día 7, un día con seis instalaciones, la línea llega a cero a media tarde: la última orden del día termina en «falta material». Abajo, los conteos cíclicos del día 3 y del día 9, con su diferencia.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html#09-diagrama-3))

El día 7 del diagrama enseña algo que los mínimos fijos no ven: **la demanda no es pareja.** Un FSM más fino repone según las órdenes ya agendadas para mañana, no según el promedio. Si mañana Jorge tiene seis instalaciones, el pedido de esta noche tiene que llevarlo a seis ONT más un margen, aunque esté sobre el mínimo. Así se juntan la agenda (capítulo [Agenda y capacidad](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)) y el inventario.

## Lo que no es del FSM

El inventario de la camioneta toca a dos vecinos, y conviene tener clara la frontera para no construir dos veces lo mismo.

**El inventario de red es del OSS.** El OSS sabe qué ONT está conectada a qué puerto de qué caja, con qué servicio y qué perfil. Ese inventario describe la red como funciona, y vive en el curso [OSS](https://aaramirez.github.io/oss/temario.html). El FSM le entrega la serie instalada al cerrar la orden; el OSS no lleva la cuenta de cuántas ONT hay en la camioneta de Jorge, ni le interesa.

**El costeo, las compras y el asiento contable son del ERP.** El ERP sabe cuánto costó cada ONT, a qué proveedor se le compró, cuánto vale el stock de la bodega y qué pasa en la contabilidad cuando una ONT queda en una casa: si es un gasto del mes o un **activo** (*asset*) que se deprecia en varios años. Cuando el stock de una camioneta cae y hay que comprar más, la orden de compra al fabricante la emite el ERP. Todo eso se cuenta en [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html).

*Diagrama: **Tres sistemas, tres preguntas sobre la misma ONT.** Tres columnas para la ONT `EJMP0002D214` de Carmen. El FSM responde «dónde está y quién la movió»: en la casa 214, instalada por Jorge con la orden de alta. El OSS responde «qué está conectado»: en el puerto 6 de la `NAP-ACA-14`, posición `0/5/3/5`, servicio `SRV-48214-01`. El ERP responde «cuánto vale»: costo de compra, proveedor, valor en libros. Las flechas de abajo muestran lo que cruza la frontera: del FSM al OSS, la serie instalada; del FSM al ERP, el consumo del día; del ERP al FSM, nada en el día a día.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html#09-diagrama-4))

Muchas plataformas traen las tres cosas juntas, y ahí está la tentación. Odoo y ERPNext, por ejemplo, tienen inventario, compras, contabilidad y servicio en campo en la misma base. Que vivan en el mismo programa no cambia la regla: el dueño del dato sigue siendo uno solo. En Fibra Ejemplo, el FSM es dueño de la ubicación del equipo mientras anda en la calle, el OSS de su lugar en la red y el ERP de su valor.

## Diferencias y pérdidas: el serial que nadie sabe dónde está

Volvamos a la mesa de la bodega. Cuando se compara el **stock teórico** (*book stock*), el que calcula el sistema, con el **conteo físico** (*physical count*), salen diferencias. La cuenta del stock teórico de una camioneta es simple:

> stock teórico = lo que se cargó − lo que se consumió en las órdenes + lo que se retiró de las casas − lo que se devolvió a la bodega

Las diferencias tienen cuatro formas, y cada una apunta a una causa distinta:

- **Faltante** (*shortage*): el sistema dice que hay y no está. Si es un serial, puede ser un equipo instalado sin registrar, uno perdido o uno robado. Si es material a granel, casi siempre es consumo no declarado.
- **Sobrante** (*overage*): está y el sistema no lo sabe. Un retiro que no se registró, o una carga que la bodega entregó sin anotar.
- **Cruzado** (*swap*): un faltante y un sobrante del mismo tipo de equipo, en la misma camioneta, con series casi iguales. Es la firma del dígito invertido. La casa 231 es el ejemplo de manual: falta la `EJMP0002E531`, sobra la `EJMP0002E351`.
- **Desconocido**: un serial que no figura en ninguna ubicación. Vino de otra camioneta en un traspaso sin registrar, o es un equipo que alguien recibió fuera del proceso.

Cuando un serial no aparece en ningún conteo, el FSM tiene una última herramienta: **preguntarle a la red**. Si la ONT está instalada en alguna parte, la OLT la ve cuando se conecta, y el OSS sabe en qué puerto. Un cruce diario entre «series que el FSM cree en camionetas» y «series que la red ve en línea» encuentra los equipos instalados sin registrar antes del conteo. Es la reconciliación que el curso de [Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/05-inventario-y-factibilidad.html) hace con el inventario de red, aplicada a la camioneta.

Cada diferencia se cierra con un **ajuste de inventario** (*inventory adjustment*): un movimiento que corrige el stock teórico y deja escrito por qué. En la casa 231, el ajuste mueve la `E531` de «camioneta de Jorge» a «casa 231», devuelve la `E351` a la camioneta y anota la causa: «serie de la orden distinta de la instalada; corregida en la OLT el mismo día; corregida en stock en el conteo». El ajuste no borra los movimientos equivocados; los compensa, para que la historia cuente lo que pasó.

### Práctica (en la terminal): Concilia el stock de tres camionetas con pandas

Con el código de ejemplo del curso, vas a calcular el stock teórico de tres camionetas de Las Acacias en noviembre (cargas menos consumos más retiros) y compararlo con un conteo físico. Necesitas Python 3.11 o más nuevo; el proyecto se descarga de `https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip`, y su `README.md` explica la instalación con un entorno virtual. Los comandos van desde la carpeta `fsm-ejemplo`, con el entorno virtual activado.

```
python -m cap09.conciliar
```

La solución del curso, `cap09/conciliar.py`, lee `datos/cargas.csv` (lo que se cargó en cada camioneta), `datos/consumos.csv` (lo que cada orden consumió o retiró, con la columna `movimiento`) y `datos/conteo.csv` (el conteo físico del 30 de noviembre), calcula el stock teórico por técnico, material y serial, lo compara con el conteo y clasifica cada diferencia («consumido sin cargar», «falta en la camioneta», «sobra en la camioneta» y posible serial mal tecleado). Las camionetas son las de Jorge (`T01`), Marta (`T02`) y Hugo (`T07`), de Cuadrillas del Valle. La parte central, si quieres escribirla tú, es esta:

```
import pandas as pd

cargas = pd.read_csv("datos/cargas.csv", dtype=str, keep_default_na=False)
consumos = pd.read_csv("datos/consumos.csv", dtype=str, keep_default_na=False)
conteo = pd.read_csv("datos/conteo.csv", dtype=str, keep_default_na=False)
for df in (cargas, consumos, conteo):
    df["cantidad"] = df["cantidad"].astype(int)

# Lo que se carga suma; lo que se consume resta; lo que se retira de una casa suma.
signo = consumos["movimiento"].map({"consumo": -1, "retiro": 1})
consumos["cantidad"] = consumos["cantidad"] * signo

claves = ["tecnico", "material", "serial"]
teorico = pd.concat([cargas, consumos]).groupby(claves)["cantidad"].sum()
fisico = conteo.groupby(claves)["cantidad"].sum()

dif = pd.DataFrame({"teorico": teorico, "fisico": fisico}).fillna(0).astype(int)
dif["diferencia"] = dif["fisico"] - dif["teorico"]
print(dif[dif["diferencia"] != 0])
```

1. Corre la solución del curso y, si escribiste la tuya, compara las dos tablas de diferencias.
2. Separa las diferencias de equipos con serial (`material` igual a `ont`) de las de material a granel.
3. En las ONT, busca pares de un faltante y un sobrante en la misma camioneta y compara las series carácter por carácter. Fíjate también en las series con stock teórico negativo: el sistema descontó una ONT que nunca se cargó en esa camioneta.

**Qué observar:** las diferencias no se reparten al azar. En la camioneta de Hugo aparecen tres pares cruzados de ONT, cada uno con la serie tecleada en stock teórico negativo (el sistema la descontó sin que nunca se hubiera cargado) y la serie real que el sistema todavía cree en la camioneta, aunque está instalada: es el mismo error de la casa 231, repetido. En la de Jorge sobra una ONT: la retiró en la orden `OT-30487` y no registró su serie. El material a granel casi siempre falta (consumo no declarado), sobre todo el cable de acometida. Esa repetición es la pista: no dice quién se llevó qué, sino qué paso del registro falla en esa camioneta.

> **Un caso real.** Un operador FTTH de la región perdía en sus conteos trimestrales una cantidad de ONT que nadie sabía explicar. Al principio lo trató como un problema de robo y endureció la firma de entregas en la bodega, sin resultado. Cuando cruzó las series «perdidas» con las que su red veía en línea, encontró que la gran mayoría estaba instalada y funcionando: eran equipos que los técnicos se pasaban entre camionetas al final del día, sin registrar el traspaso, para no volver a la bodega. Agregó a la app un botón de traspaso entre técnicos con escaneo de ambos lados y una validación en el cierre (el serial tiene que estar en la camioneta de quien cierra). Las pérdidas «inexplicables» bajaron a casi nada en dos trimestres, y las que quedaron sí eran pérdidas.

> **En la práctica.** Cuando un conteo da diferencias, la conversación con el técnico cambia mucho si se empieza por los datos y no por la sospecha. Primero se buscan los cruces (series casi iguales), después se preguntan los traspasos y por último se cruza con lo que la red ve en línea. Lo que queda después de esos tres filtros es lo que de verdad falta. Y conviene mirar el patrón por técnico durante varios meses: una diferencia aislada es un error; la misma diferencia todos los meses es un paso del proceso que ese técnico no entendió, y se arregla capacitando.

La regla con la que termina este capítulo es la del maletín: **cada serial tiene siempre un lugar conocido (bodega, camioneta, casa del cliente o de vuelta), y la orden es lo que lo mueve.**

### Pruébate

- **¿Qué diferencia hay entre un equipo serializado y un material a granel?**
  Respuesta: El serializado tiene un número de serie único y se sigue uno por uno (la ONT, el router, el decodificador); el material a granel se cuenta por cantidad (metros de cable, conectores, grapas) y solo se sabe cuánto hay en cada ubicación.
- **¿Qué tres datos de inventario registra el técnico al cerrar una orden?**
  Respuesta: El serial instalado, el serial retirado si lo hay, y los materiales consumidos con su cantidad.
- **En un conteo falta la ONT `EJMP0002E531` y sobra la `EJMP0002E351` en la misma camioneta. ¿Qué tipo de diferencia es y qué la causó probablemente?**
  Respuesta: Un cruce: dos dígitos invertidos al registrar la serie. Se instaló una y se registró la otra.
- **¿Por qué conviene que el FSM rechace el cierre si el serial instalado no está en la camioneta de quien cierra?**
  Respuesta: Porque detecta en la casa, con el técnico presente, un serial mal tecleado, un traspaso sin registrar o un equipo cargado fuera del proceso, en lugar de descubrirlo semanas después en el conteo.
- **¿Quién emite la orden de compra al fabricante cuando falta stock de ONT: el FSM, el OSS o el ERP?**
  Respuesta: El ERP. El FSM genera traspasos entre ubicaciones de la empresa (reposición de la camioneta desde la bodega), pero la compra y su costo son del ERP.
- **Con un mínimo de 3 ONT y un máximo de 8, la camioneta de Jorge queda con 2. ¿Cuántas pide el pedido de reposición?**
  Respuesta: Seis, para volver al máximo de 8. Si mañana tiene más instalaciones agendadas que ese stock, conviene pedir según la agenda.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un código de barras Code 128 y en qué se diferencia de un código QR en la cantidad de datos que guarda?
   Pista: busca «Code 128 vs QR capacidad».
2. ¿Qué métodos de valorización de inventario existen (promedio ponderado, PEPS) y cómo cambian el costo de una ONT instalada?
   Pista: busca «métodos de valuación de inventarios PEPS promedio ponderado».
3. ¿Qué es la clasificación ABC de inventarios y cómo decide cada cuánto se cuenta cada artículo?
   Pista: busca «análisis ABC inventario conteo cíclico».
4. ¿Qué norma regula en tu país el manejo de residuos de aparatos eléctricos y electrónicos, y qué obliga a hacer con un equipo descartado?
   Pista: busca «RAEE normativa» junto con el nombre de tu país.
5. ¿Cómo se calcula un stock de seguridad cuando la demanda diaria varía?
   Pista: busca «stock de seguridad fórmula desviación estándar».

### Para saber más

- [OSS, cap. 9: «La fuerza de trabajo en campo»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [ONT, cap. 12: «La vida de una ONT»](https://aaramirez.github.io/ont/12-ciclo-de-vida-de-la-ont.html) · lectura
- [OSS y BSS, capítulo 36 de Cómo funciona un telco](https://aaramirez.github.io/telco/36-oss.html) · lectura
- [Módulos de servicio en campo de la OCA para Odoo (GitHub, inglés)](https://github.com/OCA/field-service) · código abierto
