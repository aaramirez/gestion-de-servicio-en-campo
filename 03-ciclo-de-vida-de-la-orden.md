---
titulo: "Estados y ciclo de vida: de creada a cerrada (o a fallida)"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 03 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Estados y ciclo de vida: de creada a cerrada (o a fallida)

*Una orden de trabajo no está «abierta» o «cerrada»: pasa por una docena de momentos que le importan a alguien. Este capítulo recorre sus estados, quién mueve cada uno, qué saltos están prohibidos y qué se dispara en el resto de los sistemas cada vez que la orden cambia.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html.

El sábado 7 de noviembre, a la 1:34 de la tarde, un vecino de la casa 234 de Las Acacias contrató Hogar 200. Su orden de instalación tardó una semana en completarse, y en esa semana le pasó de todo: el cliente cambió la cita, Jorge llegó un miércoles a las 8:13 y nadie abrió la puerta, la orden volvió a la agenda y el sábado siguiente Camila la terminó. Si alguien hubiera preguntado a mitad de semana «¿en qué está esa orden?», la respuesta «abierta» no le habría servido a nadie.

Por eso un FSM no guarda solo si la orden está abierta o cerrada. Guarda su **estado** (*state*) y cada cambio de estado, con la hora y con quién lo hizo. El estado le dice al agente qué contestarle al cliente, al despachador qué falta hacer y al resto de los sistemas cuándo les toca actuar. Este capítulo recorre esos estados con la orden de la casa 234, que es real dentro de los datos del curso: la `OT-30380`.

## El pedido de comida a domicilio

> **Imagínalo así.** Piensa en un pedido de comida por una aplicación. La pantalla no dice «pedido abierto»: dice «recibido», «preparando», «en camino» y «entregado», y en cada paso te avisa. Cada cambio lo mueve alguien distinto: el restaurante acepta, la cocina prepara, el repartidor sale y entrega. Y hay reglas que nadie discute: un pedido no puede figurar «entregado» si nunca salió del restaurante, y si el repartidor llega y no abres, el pedido no se «cancela» como si nadie hubiera ido: queda claro que fue y que no estabas.

La orden de trabajo funciona igual. Sus estados forman una **máquina de estados** (*state machine*): una lista cerrada de estados posibles, unas **transiciones** (*transitions*) permitidas entre ellos y, para cada transición, quién puede hacerla, qué condición debe cumplirse y qué pasa después. La idea es vieja en la informática y sirve para cualquier cosa que avanza por etapas: un semáforo, un pedido, un ticket.

## Los estados de una orden y quién mueve cada uno

En Fibra Ejemplo, una orden de trabajo puede estar en nueve estados. Seis forman el **camino feliz** (*happy path*), el recorrido de una orden a la que no le pasa nada raro; tres son desvíos.

| Estado | Qué significa | Quién lo mueve |
|---|---|---|
| **creada** | La orden existe, con su tipo y sus datos, pero no tiene cita | El sistema, cuando llega el pedido del CRM, del OSS o del sistema de tickets |
| **agendada** | Tiene una ventana de cita comprometida con el cliente | El sistema o el agente, cuando el cliente elige la franja |
| **asignada** | Tiene un técnico | El despachador o el asignador automático |
| **en camino** | El técnico salió hacia la casa | El técnico, con un botón en la app |
| **en sitio** | El técnico llegó y está trabajando | El técnico, con la ubicación del teléfono como respaldo |
| **completada** | El trabajo quedó hecho y la orden tiene sus datos de cierre | El técnico, al cerrar en la app |
| **fallida** | El técnico fue, pero el trabajo no se pudo hacer | El técnico, con un motivo |
| **suspendida** | La orden espera algo que no depende del técnico: el cliente, un material, otra área | El técnico o el despachador, con un motivo |
| **cancelada** | La orden termina sin que el trabajo se haga | El agente o el sistema, con un motivo |

*Diagrama: **La máquina de estados de la orden de trabajo.** En la fila de arriba, de izquierda a derecha, el camino feliz: creada, agendada, asignada, en camino, en sitio y completada. Debajo, los tres desvíos: fallida y suspendida, que vuelven a «agendada» con una flecha punteada, y cancelada, a la que se llega desde casi todos los estados anteriores a la visita. Las dos flechas que salen y vuelven al mismo estado son la reprogramación (agendada → agendada) y la reasignación (asignada → asignada). Completada y cancelada tienen doble borde: son finales, de ellas no sale ninguna flecha. Dentro de cada estado, en gris, quién lo mueve.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html#03-diagrama-1))

Fíjate en dos detalles del cuadro. El primero: **cada estado tiene un dueño distinto.** El sistema crea, el agente agenda, el despachador asigna y el técnico mueve todo lo que pasa en la calle. Eso no es una formalidad: si una orden se queda tres días en «asignada» sin pasar a «en camino», la pregunta va al despacho; si se queda en «en sitio» desde las 9 de la mañana, va al técnico.

El segundo: **«en camino» y «en sitio» los marca el técnico.** Son los dos estados que más le importan al cliente («¿dónde está el técnico?») y los únicos que dependen de que alguien apriete un botón en la calle. El capítulo 7 muestra cómo la app usa la ubicación del teléfono para comprobarlos, y qué hace cuando no hay señal.

La orden de la casa 234 se ve así en el archivo de eventos del curso: doce filas, una por cada cambio.

```
orden     momento           estado      tecnico  motivo
OT-30380  2026-11-07 13:34  creada
OT-30380  2026-11-07 13:51  agendada
OT-30380  2026-11-08 19:10  agendada             REPROGRAMADA_CLIENTE
OT-30380  2026-11-10 18:14  asignada    T01
OT-30380  2026-11-11 08:00  en_camino   T01
OT-30380  2026-11-11 08:13  en_sitio    T01
OT-30380  2026-11-11 08:31  fallida     T01      CLIENTE_AUSENTE
OT-30380  2026-11-11 09:32  agendada             NUEVA_VISITA
OT-30380  2026-11-13 18:00  asignada    T04
OT-30380  2026-11-14 10:54  en_camino   T04
OT-30380  2026-11-14 11:07  en_sitio    T04
OT-30380  2026-11-14 12:42  completada  T04
```

`T01` es Jorge y `T04` es Camila. Lee la historia de arriba abajo y ya sabes todo lo que le pasó a esa orden, en qué orden y por qué. Esa es la diferencia entre guardar un estado y guardar una **historia de eventos** (*event history*): el último estado dice dónde está la orden; la historia dice cómo llegó ahí.

## Transiciones prohibidas

Una máquina de estados no es solo una lista de estados: es, sobre todo, una lista de **lo que no se puede hacer**. En Fibra Ejemplo, desde cada estado solo se puede ir a algunos:

- Desde **creada**: a agendada o a cancelada.
- Desde **agendada**: a agendada (reprogramar), asignada, suspendida o cancelada.
- Desde **asignada**: a asignada (reasignar), en camino, agendada (devolverla a la agenda), suspendida o cancelada.
- Desde **en camino**: a en sitio, a asignada (no llegó y vuelve a la cola) o a suspendida.
- Desde **en sitio**: a completada, fallida o suspendida.
- Desde **fallida** y **suspendida**: a agendada (otra cita) o a cancelada.
- Desde **completada** y **cancelada**: a ninguno. Son finales.

Todo lo demás está prohibido, y cada prohibición evita un error concreto:

- **No se completa una orden que nadie empezó.** De «asignada» a «completada» no hay camino: falta la llegada. Si el sistema lo permitiera, un técnico podría cerrar desde la casa una visita que nunca hizo, y el cliente recibiría una encuesta sobre un trabajo que no existió.
- **No se cancela una orden con el técnico en la puerta.** Desde «en sitio» no se va a «cancelada». Si el técnico llegó y no pudo trabajar, la orden pasa a «fallida» con su motivo; recién después, si corresponde, alguien la cancela. Así queda registrado que hubo una visita, que costó tiempo y combustible.
- **No se reabre una orden completada.** Si la casa vuelve a fallar a la semana, no se «reabre» la instalación: se crea una orden nueva, de reparación o de garantía, enlazada con la anterior. Reabrir borraría justo el dato que el capítulo 13 necesita para contar reincidencias.

Además de las transiciones permitidas, algunas tienen una **guarda** (*guard*): una condición que se comprueba antes de dejar pasar. Para pasar a «completada», la orden tiene que tener los datos de cierre que pide su tipo (el serial instalado en una instalación, el código de causa en una reparación, como vimos en el capítulo 2). Para pasar a «fallida», «suspendida» o «cancelada», hace falta un motivo. Una transición permitida sin su guarda cumplida también se rechaza.

Pruébalo con una orden de instalación: muévela por sus estados e intenta los saltos que no deberían poder hacerse.

> **Laboratorio interactivo: Máquina de estados**
>
> Una orden de instalación en Las Acacias, con un botón por cada estado. Muévela por el camino feliz y mira, en cada transición, quién la hizo y qué avisos y movimientos de stock dispara. Después intenta saltos prohibidos (de asignada a completada, de en sitio a cancelada, salir de completada) y lee qué responde el sistema. Prueba también cerrar sin serial o pasar a fallida sin motivo.
>
> Pasar a un estado (los de borde azul están permitidos desde el actual; los demás, pruébalos igual):
>
> Las reglas son las de `api/maquina.py` del código de ejemplo: transiciones permitidas, motivos obligatorios y efectos que van a la bandeja de salida.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html#03-lab-1

### Práctica (en la terminal): Prueba las transiciones en el código de ejemplo

El código del curso guarda las reglas de la máquina de estados en un solo archivo, `api/maquina.py`. Vas a preguntarle qué transiciones permite, intentar una prohibida y leer la historia de la orden de la casa 234. Hazlo en la carpeta `fsm-ejemplo` del capítulo 2, con el entorno virtual activado.

```
python -c "from api.maquina import permitidas; print(permitidas('en_sitio'))"
python -c "from api.maquina import verificar; verificar('asignada', 'completada')"
python -c "from api.maquina import verificar; verificar('en_sitio', 'fallida')"
python -c "import pandas as pd; e = pd.read_csv('datos/eventos.csv'); print(e[e.orden == 'OT-30380'].to_string(index=False))"
```

1. El primer comando lista adónde se puede ir desde «en sitio». Cámbialo por otros estados (`'creada'`, `'fallida'`, `'completada'`) y compara con la lista de la sección.
2. El segundo intenta completar una orden que nunca salió hacia la casa. Lee la última línea del error.
3. El tercero intenta pasar a «fallida» sin motivo. Mira qué error da y por qué es distinto del anterior.
4. El cuarto muestra la historia completa de la `OT-30380`. Cuenta cuántas veces pasó por «agendada» y con qué motivo.

**Qué observar:** el error del segundo comando no solo dice «no»: dice desde dónde se intentó, adónde y cuáles eran las salidas válidas, que es lo que necesita la persona que lo recibe para corregir. El tercero falla por otra razón: la transición está permitida, pero le falta la guarda, el motivo. Y en la historia de la casa 234, «agendada» aparece tres veces: la primera cita, la reprogramación que pidió el cliente y la nueva cita después de la visita fallida. Y si preguntas desde `completada`, la lista sale vacía: es un estado final.

## Suspendida y pendiente: esperando a alguien

No todas las órdenes que se detienen han fallado. A veces el técnico llega, empieza y descubre que no puede terminar por algo que no depende de él: la caja NAP de la manzana no tiene puertos libres aunque el inventario decía que sí, falta un tramo de acometida más largo que el que llevaba, o el cliente pide volver otro día porque el dueño de la casa no está para autorizar la perforación.

Para eso está **suspendida**. En muchos operadores se le dice «pendiente», con un apellido que dice qué se espera: pendiente de cliente, pendiente de material, pendiente de otra área. En el FSM de Fibra Ejemplo es un solo estado, y el apellido va en el motivo: `FALTA_MATERIAL`, por ejemplo.

La diferencia entre suspendida y fallida es quién tiene la pelota. En una orden **fallida** el trabajo no se hizo, pero no hay nada que esperar: se vuelve a agendar y ya. En una **suspendida**, la orden no puede avanzar hasta que otro haga algo: la bodega mande el material, el área de planta libere un puerto, el cliente confirme. Por eso las suspendidas tienen un riesgo propio: **se olvidan.** Un tablero que muestre las órdenes suspendidas por motivo y por antigüedad, y que avise cuando una pasa de cierta edad, es de lo primero que un supervisor como Leonor revisa cada mañana.

Hay un segundo efecto, más sutil. Muchos contratos de servicio miden el tiempo de reparación y descuentan el tiempo en que la orden esperaba al cliente: el reloj del **SLA** (*Service Level Agreement*, acuerdo de nivel de servicio) se detiene mientras la orden está suspendida por el cliente y vuelve a correr cuando el cliente responde. Por eso el motivo de la suspensión no es un detalle: decide si ese tiempo cuenta contra el operador o no. El capítulo 15 vuelve sobre los relojes del SLA.

## Fallida no es cancelada

Las dos palabras parecen sinónimos y no lo son. La regla es simple: **fallida quiere decir que el técnico fue; cancelada, que la orden terminó sin el trabajo.** Una orden puede pasar por fallida una o dos veces y terminar completada, como la de la casa 234. Una orden cancelada, en cambio, ya no va a completarse nunca.

*Diagrama: **Fallida y cancelada, con sus motivos.** Dos columnas. A la izquierda, fallida: el técnico fue y no pudo trabajar; sus motivos son cliente ausente y sin acceso, y la orden vuelve a la agenda. A la derecha, cancelada: la orden termina; sus motivos son cancelada por el cliente, dos ausencias seguidas, equipo no recuperado en un retiro y cancelada por una avería masiva. Debajo de cada motivo, una barra con cuántas veces aparece en las órdenes de octubre y noviembre del curso. La flecha del medio muestra el paso de una a la otra: dos visitas fallidas seguidas convierten la orden en cancelada.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html#03-diagrama-2))

El motivo importa tanto como el estado, porque cada motivo lleva a una acción distinta:

- **Cliente ausente** (`CLIENTE_AUSENTE`): el técnico tocó el timbre, esperó, llamó y nadie abrió. Se reagenda, y el capítulo 4 cuenta cómo se prueba y si se cobra.
- **Sin acceso** (`SIN_ACCESO`): había alguien, pero no se pudo entrar o llegar al lugar: un portón cerrado, un perro suelto, un edificio que no autorizó. Se reagenda, a veces con otra persona del lado del cliente.
- **Cancelada por el cliente** (`CANCELADA_CLIENTE`): el cliente ya no quiere la visita. Si era una instalación, la venta se cayó y eso le importa al área comercial.
- **Dos ausencias** (`CANCELADA_DOS_AUSENCIAS`): en Fibra Ejemplo, una orden que falla dos veces seguidas por ausencia se cancela y vuelve al CRM, que decide si contactar al cliente.
- **Equipo no recuperado** (`EQUIPO_NO_RECUPERADO`): un retiro que no logró recuperar la ONT. Para el inventario y para finanzas, ese equipo pasa a otra cuenta.
- **Avería masiva** (`CANCELADA_AVERIA_MASIVA`): la reparación ya no hace falta, porque la falla era de la red y volvió sola cuando la red se arregló.

Sin el motivo, una tasa de «órdenes no completadas» del 10 % no dice nada. Con el motivo, dice si el problema son los clientes que no están, las direcciones mal cargadas, los retiros que nadie quiere recibir o una avería que inundó la agenda.

La industria hace la misma distinción en sus contratos. La API de órdenes de trabajo del TM Forum, la que el curso [OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) presenta junto a la de citas, tiene estados separados para fallida y cancelada. Míralo tú.

### Práctica (en la terminal): Lee los estados de una orden de trabajo en la norma

El **TM Forum**, la asociación de la industria de telecomunicaciones que publica APIs abiertas, define en la **TMF697** (*Work Order Management*, gestión de órdenes de trabajo) cómo un sistema le pide una orden de trabajo a otro y le avisa cada cambio. Vas a descargar su especificación, que es un archivo de texto público, y comparar sus estados con los de Fibra Ejemplo.

```
# Windows (PowerShell)
curl.exe -sL -o tmf697.json https://raw.githubusercontent.com/tmforum-apis/TMF697_Work_Order/main/TMF697-WorkOrder-v4.0.0.swagger.json
$d = Get-Content tmf697.json -Raw | ConvertFrom-Json
$d.definitions.WorkOrderStateType.enum
$d.paths.PSObject.Properties.Name

# macOS y Linux
curl -sL -o tmf697.json https://raw.githubusercontent.com/tmforum-apis/TMF697_Work_Order/main/TMF697-WorkOrder-v4.0.0.swagger.json
grep -A 14 '"WorkOrderStateType": {' tmf697.json
grep -o '"/[a-zA-Z/{}]*"' tmf697.json | sort -u
```

1. Lee la lista de estados (`WorkOrderStateType`). Busca `failed` y `cancelled` y comprueba que son dos estados distintos.
2. Busca equivalentes de los estados de Fibra Ejemplo: `acknowledged` (recibida), `inProgress` (en curso), `held` (retenida), `pending` (pendiente), `completed` (completada).
3. Mira la lista de direcciones (*paths*) y busca `/listener/workOrderStateChangeEvent`: es por donde un sistema se entera de cada cambio de estado de otro.
4. Borra el archivo cuando termines.

**Qué observar:** la norma tiene `failed` y `cancelled` separados, y hasta dos estados para una cancelación que todavía se está evaluando (`assessingCancellation`, `pendingCancellation`). Lo que **no** tiene son «en camino» y «en sitio»: el contrato entre sistemas habla de la orden en curso (`inProgress`), y el detalle de la calle queda dentro del FSM. Es la misma frontera del capítulo 1: el FSM es dueño de la visita, y a los demás les cuenta lo que necesitan. Si ves otros estados, puede que el TM Forum haya publicado una versión más nueva en el mismo repositorio.

## Lo que dispara cada cambio de estado

El estado de la orden no le sirve solo al FSM. Cada transición es una noticia que a otro sistema le hace falta, y por eso cada una tiene **efectos** (*side effects*): mensajes que el FSM manda o tareas que se disparan.

| Transición a | Qué se dispara | Quién lo recibe |
|---|---|---|
| agendada | `cita_confirmada`: el cliente recibe la confirmación de su franja | CRM |
| en camino | `tecnico_en_camino`: el aviso de «va en camino», con la hora estimada | CRM |
| completada | `orden_completada`: el CRM lo muestra y manda la encuesta | CRM |
| completada | `resultado_de_campo`: el serial, el puerto usado y la potencia, que destraban la activación | OSS |
| completada | `consumo_de_materiales`: lo que salió de la camioneta, para el stock y el costo | ERP |
| fallida | `visita_fallida`: el CRM avisa al cliente y le ofrece otra cita | CRM |
| suspendida | `orden_suspendida`: el cliente sabe que su orden espera algo | CRM |
| cancelada | `orden_cancelada`: el pedido de origen se entera | CRM |

Hay un tercer tipo de efecto que no sale de una transición sino del reloj: **la alerta de SLA.** Si una orden de reparación lleva demasiado tiempo en «agendada» o en «asignada» y se acerca el plazo comprometido, el FSM avisa al despachador antes de que se venza. Para eso necesita saber a qué hora entró la orden a cada estado, otra razón para guardar la historia completa.

*Diagrama: **Qué pasa cuando Camila aprieta «Completar».** Cinco participantes: la app de Camila, el FSM, el CRM, el OSS y el ERP; el tiempo corre hacia abajo. En la transición (① y ②), la app manda el cierre con el serial `EJMP000517F9` y la potencia, y el FSM comprueba la guarda (están los datos que pide una instalación) y guarda el evento «completada». En los efectos (③ a ⑤), el FSM publica tres mensajes: al CRM, que la orden se completó; al OSS, el resultado de campo, con el serial y el puerto, y al ERP, el consumo de materiales. En las consecuencias (⑥ a ⑧), cada sistema actúa por su cuenta: el CRM manda la encuesta, el OSS actualiza el inventario y cierra la orden de servicio, y el ERP registra el costo. A la derecha, las fases: el FSM solo es dueño de las dos primeras.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html#03-diagrama-3))

Fíjate en que el FSM **no espera** a que el OSS cierre la orden de servicio para dar la orden de trabajo por completada, ni le pregunta al ERP si está de acuerdo. Publica el cambio y deja que cada uno actúe. Eso tiene una consecuencia práctica que el capítulo 17 resuelve con código: si el mensaje al ERP se pierde porque el ERP estaba caído, la orden queda completada en el FSM y el stock de la camioneta queda mal. Por eso los mensajes no se mandan «al aire»: se guardan en una **bandeja de salida** (*outbox*) junto con el cambio de estado, y se reintentan hasta que llegan.

> **Un caso real.** Un operador FTTH de la región tenía en su sistema de campo un solo estado de cierre, «cerrada», que usaban por igual las instalaciones hechas, las visitas en que el cliente no estaba y las que el cliente había cancelado por teléfono. El indicador de instalaciones del mes salía alto, el área comercial no entendía por qué había tantos clientes sin facturar y el call center recibía llamadas de clientes que esperaban un técnico que ya figuraba «cerrado». Separar completada, fallida y cancelada, con motivos obligatorios, hizo bajar el indicador de instalaciones de un día para otro. No se había instalado menos: simplemente se dejó de contar como instalación lo que no lo era, y se pudo ver cuántas visitas se perdían por ausencia del cliente.

## Una orden, muchas visitas

La orden de la casa 234 tuvo **dos visitas**: la del miércoles 11, de Jorge, que terminó en fallida, y la del sábado 14, de Camila, que terminó completada. Pero fue **una sola orden**. Esa diferencia es una de las decisiones de diseño más importantes de un FSM.

La **orden** es el trabajo que hay que hacer: instalar el servicio en la casa 234. La **visita** (*visit* o *appointment*) es cada vez que un técnico va: un día, una hora, una persona, un resultado. Una orden puede necesitar varias visitas porque el cliente no estaba, porque faltó material o porque el trabajo es largo y se hace en dos días. Pero el cliente pidió una sola cosa, y los indicadores tienen que poder contarla una sola vez.

Separarlas permite medir dos cosas distintas que se confunden siempre. **¿Cuánto tardó el trabajo?** Se mide en la orden, desde que se creó hasta que se completó: en la casa 234, una semana. **¿Cuánto costó?** Se mide en las visitas: dos traslados, dos técnicos, una hora perdida un miércoles por la mañana. Un FSM que guarda solo la orden no puede decir cuántas visitas fallidas hubo; uno que guarda solo visitas cuenta cada una como un trabajo distinto y la instalación de la casa 234 aparece dos veces.

*Diagrama: **La orden de la casa 234, en una línea de tiempo.** De izquierda a derecha, del sábado 7 al sábado 14 de noviembre. Arriba, una sola barra larga: la orden `OT-30380`, de creada a completada, con su color por estado. Debajo, dos barras cortas: las dos visitas. La primera, del miércoles 11, de Jorge: en camino 8:00, en sitio 8:13, fallida por cliente ausente 8:31. La segunda, del sábado 14, de Camila: en camino 10:54, en sitio 11:07, completada 12:42. Las marcas sobre la barra de la orden son las dos reprogramaciones: la que pidió el cliente el domingo 8 y la nueva cita después de la visita fallida. Abajo, las dos cuentas: el tiempo de la orden (siete días) y el tiempo de técnico en la casa (18 minutos perdidos y 95 de trabajo).* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html#03-diagrama-4))

Reprodúcela y mide cuánto tiempo pasó en cada estado.

> **Laboratorio interactivo: La línea de tiempo de la orden**
>
> La historia real de la orden `OT-30380`, de la casa 234: dos reprogramaciones y una visita fallida. Avanza evento por evento o reprodúcela, y mira en la barra cuánto tiempo pasó en cada estado. Al final, compara el tiempo total de la orden con el tiempo que los técnicos pasaron en la casa, y cambia la regla para ver qué indicador cambia si contaras cada visita como una orden.
>
> Los eventos son los de la orden `OT-30380` en `datos/eventos.csv` del código de ejemplo. T01 es Jorge y T04 es Camila.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html#03-lab-2

> **En la práctica.** Si trabajas en atención, el estado de la orden es la respuesta que buscas cuando el cliente pregunta por su técnico: «asignada» quiere decir que hay alguien, pero todavía no salió; «en camino», que va hacia allá, y «fallida» con «cliente ausente», que alguien fue. Esa última conversación es muy distinta de «el técnico no vino». Si trabajas en despacho, mira las órdenes que llevan mucho tiempo en un mismo estado: una suspendida de hace cinco días es un cliente esperando algo que nadie está haciendo. Y si trabajas en sistemas, resiste la tentación de agregar un botón para «reabrir» o para «corregir el estado»: cada atajo así rompe la historia que después usan los indicadores.

La idea con la que cierra este capítulo es la del pedido de comida: **cada estado tiene un dueño, cada salto tiene una regla y cada cambio le avisa a alguien.**

### Pruébate

- **¿Qué diferencia hay entre guardar el estado de una orden y guardar su historia de eventos?**
  Respuesta: El estado dice dónde está la orden ahora; la historia guarda cada cambio con su hora, quién lo hizo y su motivo. Con la historia se puede saber cuánto tiempo pasó en cada estado, cuántas veces se reprogramó y cuántas visitas hubo.
- **¿Por qué no se puede pasar de «asignada» a «completada»?**
  Respuesta: Porque falta la llegada del técnico. Si se permitiera, se podría cerrar una visita que nunca se hizo.
- **El técnico llega y el cliente no está. ¿La orden pasa a fallida o a cancelada? ¿Por qué importa?**
  Respuesta: A fallida, con el motivo cliente ausente: el técnico fue, y eso costó tiempo. La orden vuelve a la agenda. Cancelada es para cuando la orden termina sin el trabajo, por ejemplo después de dos ausencias o si el cliente desiste.
- **¿Qué es una guarda en una máquina de estados? Da un ejemplo de Fibra Ejemplo.**
  Respuesta: Es una condición que se comprueba antes de permitir una transición. Por ejemplo, para pasar a completada, una instalación debe tener el serial instalado; para pasar a fallida, hace falta un motivo.
- **¿Qué mensajes publica el FSM cuando una instalación pasa a completada, y a quién?**
  Respuesta: Al CRM, que la orden se completó; al OSS, el resultado de campo (serial, puerto, potencia), y al ERP, el consumo de materiales.
- **La orden de la casa 234 tuvo dos visitas. ¿Cuántas instalaciones debe contar el indicador del mes? ¿Y cuántos traslados de técnico costó?**
  Respuesta: Una sola instalación, porque es una orden. Costó dos traslados y dos visitas, una de ellas fallida.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un autómata finito y qué tienen en común un semáforo, una máquina expendedora y una orden de trabajo?
   Pista: busca «autómata finito determinista ejemplos».
2. ¿Qué es un diagrama de estados de UML y qué símbolos usa para los estados iniciales, finales y las guardas?
   Pista: busca «diagrama de máquina de estados UML».
3. ¿Qué es un swagger u OpenAPI y por qué las APIs se publican como un archivo JSON?
   Pista: busca «especificación OpenAPI».
4. ¿Qué diferencia hay entre una notificación por *webhook* y que un sistema consulte cada tanto si hubo cambios?
   Pista: busca «webhook frente a polling».
5. ¿Qué es el patrón de diseño *event sourcing* y qué ventajas y costos tiene guardar solo eventos?
   Pista: busca «event sourcing Martin Fowler».

### Para saber más

- [TMF697 Work Order Management: especificación en GitHub (TM Forum, inglés)](https://github.com/tmforum-apis/TMF697_Work_Order) · norma
- [La fuerza de trabajo en campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Máquina de estados (Wikipedia)](https://es.wikipedia.org/wiki/M%C3%A1quina_de_estados) · lectura
- [transitions: una biblioteca de máquinas de estados para Python (GitHub, inglés)](https://github.com/pytransitions/transitions) · código
- [Las etapas que trae el FSM de la OCA para Odoo (GitHub, inglés)](https://github.com/OCA/field-service/blob/18.0/fieldservice/data/fsm_stage.xml) · código

Lo que te llevas: **el estado de la orden es un contrato entre sistemas: cada transición tiene un dueño, una regla y un efecto.**
