---
titulo: "El cierre: códigos de cierre, códigos de causa y datos que sirvan"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 10 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# El cierre: códigos de cierre, códigos de causa y datos que sirvan

*Al terminar cada visita, el técnico deja dos códigos que después leen la reincidencia, las garantías, el pago a contratistas y los indicadores. Este capítulo muestra cómo se diseña ese catálogo, qué reglas protegen el cierre y qué pasa cuando un código queda mal.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html.

Lunes por la mañana en la central Norte. Leonor, la supervisora de campo, quiere responder una pregunta simple antes de la reunión de las diez: ¿por qué hubo tantas reparaciones en Las Acacias la semana pasada? Abre el FSM, filtra las reparaciones cerradas y agrupa por el campo «resultado». La lista que le devuelve el sistema tiene 61 valores distintos para 70 órdenes: «Solucionado», «solucionado ok», «se cambió ONT», «cambio de ONT por falla», «cliente con router propio», «OK», «se limpió conector», «limpieza de conector y prueba», «otros», «ver observaciones»…

No hay pregunta que se pueda responder con eso. No se sabe cuántas fallas fueron del equipo, cuántas de la instalación, cuántas de la red. No se puede reclamar al fabricante, ni cargar una garantía al contratista, ni excluir la avería del domingo de la reincidencia. Todo el trabajo de una semana de técnicos quedó escrito, y nada de eso se puede contar.

Este capítulo trata del último minuto de cada visita: qué se registra al cerrar, cómo se diseña el catálogo de códigos para que sirva, qué reglas impiden cerrar con datos malos y cómo se corrige un código equivocado sin borrar la historia.

## El parte médico

> **Imagínalo así.** Cuando sales de una guardia médica, el parte no dice «paciente atendido». Dice tres cosas: el diagnóstico («esguince de tobillo, grado 2»), el tratamiento («inmovilización y antiinflamatorio») y la recomendación («control en siete días»). El diagnóstico sale de una lista que comparten todos los médicos del mundo, la clasificación internacional de enfermedades, y por eso se puede contar cuántos esguinces hubo en un año en un país entero. Si cada médico lo escribiera con sus palabras, nadie sabría si los esguinces suben o bajan.

El cierre de una orden de trabajo es ese parte. El técnico ya resolvió (o no) lo que tenía que hacer; ahora deja escrito qué pasó, con palabras que otros puedan leer sin él. Y igual que el diagnóstico médico, la parte que se cuenta sale de una lista cerrada: el **catálogo de códigos** (*code catalog*). El texto libre sigue existiendo, como las observaciones del médico, pero no es lo que se suma.

## Código de cierre y código de causa

Fibra Ejemplo, como la mayoría de los FSM, pide dos códigos distintos, porque responden dos preguntas distintas.

El **código de cierre** (*closure code*, *completion code*) dice **qué pasó con la orden**: si se completó, si no se pudo hacer y por qué, si se canceló. Lo tiene toda orden que termina, sea una instalación, una reparación o un retiro, y es el que mueve el estado final de la orden (capítulo [El ciclo de vida de la orden](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html)).

El **código de causa** (*cause code*, *root cause code*) dice **qué tenía la falla**. Solo lo llevan las órdenes que reparan algo: reparaciones y garantías. Una instalación no tiene causa, porque no había nada roto; un retiro tampoco.

Estos son los dos catálogos de Fibra Ejemplo, los mismos que usan los datos del código de ejemplo del curso:

| Código de cierre | Estado final | Qué significa |
|---|---|---|
| `COMPLETADA` | completada | Se hizo el trabajo y se verificó el servicio |
| `COMPLETADA_SIN_FALLA` | completada | Reparación en la que no se encontró falla; va con la causa `SIN-FALLA` |
| `CLIENTE_AUSENTE` | fallida | Nadie en la casa dentro de la ventana; se reagenda |
| `SIN_ACCESO` | fallida | El cliente está, pero no se puede llegar al punto de trabajo (edificio, permiso, peligro) |
| `FALTA_MATERIAL` | suspendida | Faltó un equipo o material; vuelve a la agenda |
| `CANCELADA_CLIENTE` | cancelada | El cliente desistió antes o en la puerta |
| `CANCELADA_DOS_AUSENCIAS` | cancelada | Dos visitas seguidas con cliente ausente; el caso vuelve al CRM |
| `CANCELADA_AVERIA_MASIVA` | cancelada | La orden quedó absorbida por una avería masiva y se resolvió sin visita |
| `EQUIPO_NO_RECUPERADO` | cancelada | Retiro en el que el cliente no entregó el equipo |

| Código de causa | Familia | Qué significa |
|---|---|---|
| `RED-AVERIA-MASIVA` | Red | Falla de la red que afecta a muchas casas a la vez (una tarjeta de la OLT, un corte troncal) |
| `RED-CORTE-ACOMETIDA` | Red | La acometida está cortada o dañada en la calle, fuera de la casa |
| `RED-NAP-HUMEDAD` | Red | Humedad o suciedad en la caja de la manzana |
| `EQUIPO-ONT-FALLA` | Equipo | La ONT no funciona: hardware dañado |
| `EQUIPO-ONT-ALIMENTACION` | Equipo | La fuente de alimentación de la ONT está dañada |
| `INST-CONECTOR-SUCIO` | Instalación | Conector sucio o mal armado en la instalación |
| `INST-ACOMETIDA-MAL-FIJADA` | Instalación | Acometida tensada, curvada o mal sujeta desde la instalación |
| `INST-WIFI-CONFIG` | Instalación | Equipo mal ubicado o Wi-Fi mal configurado al instalar |
| `CASA-LATIGUILLO-DANADO` | Casa del cliente | Latiguillo o cable interno dañado por el cliente o por terceros |
| `CASA-SIN-ENERGIA` | Casa del cliente | La ONT estaba desenchufada o sin energía en la casa |
| `SIN-FALLA` | Sin falla | Se revisó todo y funcionaba; no se encontró causa |

Nueve códigos de cierre y once de causa. Con eso se cuenta casi todo lo que el resto del curso necesita: la reincidencia del capítulo [Reincidencias](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html), el Pareto de [Causa raíz y contratistas](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html), la garantía de [Garantías y RMA](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html) y los indicadores de [Indicadores](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html).

Los dos códigos se combinan, y la combinación también tiene reglas. `COMPLETADA_SIN_FALLA` va siempre con `SIN-FALLA`; una orden `CLIENTE_AUSENTE` no puede tener causa, porque nadie revisó nada; una avería masiva cancelada conserva su causa `RED-AVERIA-MASIVA`, porque esa es justamente la información que la reincidencia necesita para excluirla.

## Diseñar el catálogo

El catálogo de arriba parece obvio una vez escrito, pero detrás hay cuatro reglas de diseño que casi todos los operadores aprenden por las malas.

**Pocos códigos.** Un técnico elige el código en un teléfono, de pie en una vereda, con el cliente esperando. Con ocho o doce opciones elige bien; con sesenta elige la primera que se parece o la que eligió ayer. Cada código de más reparte los mismos casos en más casillas y vuelve cada casilla menos confiable. La prueba práctica es simple: si dos técnicos con experiencia, frente a la misma falla, no eligen el mismo código, sobran códigos o faltan definiciones.

**Sin «otros».** La casilla «otros» es la más cómoda de un formulario y la más cara de un catálogo. Si existe, se llena: es la respuesta segura cuando el técnico duda, y en pocos meses se convierte en el código más usado. Todo lo que cae ahí se pierde para el análisis. Un catálogo sin «otros» obliga a elegir, y cuando de verdad no hay código para algo, ese es un dato valioso: alguien tiene que agregar el código que falta, con su definición. Para que nadie quede trabado, la app permite marcar «no encuentro el código» con una nota, que llega al dueño del catálogo y no a los indicadores.

**Jerárquicos.** Cada código de causa tiene la forma `FAMILIA-DETALLE`. La familia responde la pregunta gruesa (¿fue la red, el equipo, la instalación, la casa del cliente o nada?) y el detalle, la fina. La jerarquía permite contar a dos niveles: la reunión de gerencia mira cinco familias; la de calidad, los once códigos. Y permite crecer sin romper: si mañana hace falta `INST-ROSETA-FLOJA`, se agrega dentro de su familia y todos los reportes por familia siguen funcionando.

**Con definición escrita.** Cada código tiene una línea que dice cuándo se usa, cuándo no, y qué evidencia lo respalda. `INST-CONECTOR-SUCIO`: «el conector de la instalación tenía suciedad visible o la potencia mejoró más de 1 dB al limpiarlo; no usar si el conector sucio está en la caja de la manzana (eso es `RED-NAP-HUMEDAD`)». Sin la definición, dos supervisores leen el mismo código de dos maneras y los técnicos aprenden la del que los controla.

*Diagrama: **El catálogo de causas como árbol.** En la raíz, «¿qué tenía la falla?». Cinco ramas, una por familia, cada una con su color: red del operador, equipo, instalación, casa del cliente y sin falla. De cada familia cuelgan sus códigos de detalle: tres de la red, dos del equipo, tres de la instalación, dos de la casa del cliente y uno sin falla. Debajo de cada familia, quién la usa después: la red excluye de la reincidencia, el equipo dispara el RMA al fabricante, la instalación dispara la garantía de mano de obra, la casa del cliente la decide el CRM y la tasa de sin falla vigila que no se escondan causas. A la derecha, tachada, la casilla «otros», que no existe.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html#10-diagrama-1))

Ahora te toca a ti. Tienes cuarenta descripciones reales del estilo de las que escriben los técnicos, y un catálogo que puedes recortar o ampliar.

> **Laboratorio interactivo: Diseña el catálogo**
>
> Cuarenta descripciones de cierre escritas por técnicos de Las Acacias, cada una con el código que le toca. Quita códigos del catálogo y mira a dónde van a parar sus descripciones: a «otros», si existe, o al código equivocado más cercano, si no. Mira qué indicadores del resto del curso se vuelven imposibles de calcular.
>
> Códigos del catálogo (quita los que quieras):
>
> Si un código no existe, el técnico elige el más parecido que quede (con «otros», elige «otros» la mitad de las veces que duda). Las descripciones marcadas en naranja quedaron mal clasificadas.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html#10-lab-1

Fíjate en lo que pasa al sacar `RED-AVERIA-MASIVA`: las reparaciones del domingo de la tarjeta 5 caen en `SIN-FALLA` o en «otros», y la reincidencia de Raúl se dispara, como cuenta el capítulo [Reincidencias](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html). Un código que falta no solo esconde un dato: culpa a alguien.

## Las cinco familias de causa

Cada familia corresponde a un tramo del camino que recorre la luz desde la central hasta el teléfono del cliente, y a un responsable distinto. Elegir bien la familia es lo más importante del cierre; el detalle ayuda, pero la familia decide quién paga y qué se corrige.

**Red del operador.** Todo lo que está antes de la acometida o fuera de la casa y es de Fibra Ejemplo: la OLT y su tarjeta, la fibra de distribución, la caja de la manzana (`NAP-ACA-NN`), la acometida en la calle. Se reconoce porque la falla está «aguas arriba» de la roseta: la potencia ya llega mal a la casa, o falta en varias casas a la vez. Una avería masiva, como la caída de la tarjeta 5 de la `OLT-NORTE-1`, es de esta familia aunque cada casa tenga su orden. La planta y sus valores son del curso [GPON](https://aaramirez.github.io/gpon/temario.html).

**Equipo.** La ONT o su fuente, el aparato que el operador entrega en comodato. Se reconoce porque la potencia llega bien a la roseta (dentro del umbral de −24 dBm de Fibra Ejemplo) y el equipo igual no funciona: no enciende, se reinicia solo, no levanta el enlace. El curso de [ONT](https://aaramirez.github.io/ont/temario.html) explica cómo se diagnostica.

**Instalación.** Lo que quedó mal hecho en la visita de instalación: un conector, una acometida, el Wi-Fi. Se reconoce porque la falla vuelve a lo que se tocó en esa visita y casi siempre aparece en los primeros meses. Es la familia que dispara la garantía de mano de obra.

**Casa del cliente.** Lo que pasó dentro de la casa, después de la instalación, y no es responsabilidad del técnico: el latiguillo pisado bajo el sillón de Carmen, la ONT desenchufada para conectar la aspiradora. Se reconoce por la evidencia física, y por eso esta familia siempre exige foto: es la más tentadora para esconder una mala instalación.

**Sin falla.** El técnico revisó todo y funcionaba. Es un resultado legítimo, porque a veces la falla fue un corte de luz que ya pasó o un problema del teléfono del cliente. Pero una tasa de `SIN-FALLA` que sube es una señal: o hay fallas intermitentes que nadie encuentra, o hay técnicos que prefieren no comprometerse con una causa.

*Diagrama: **Dónde vive cada familia de causa.** El camino de la luz de izquierda a derecha, sobre dos franjas: la red del operador y la casa del cliente. En la red, la `OLT-NORTE-1`, la fibra de distribución, la caja `NAP-ACA-14` y la acometida en la calle, con los códigos `RED-AVERIA-MASIVA`, `RED-NAP-HUMEDAD` y `RED-CORTE-ACOMETIDA` señalando cada tramo. En la casa, la roseta, el latiguillo y la ONT con su fuente. Sobre la acometida, la roseta y el Wi-Fi, una banda verde marca lo que tocó el instalador (`INST-…`); sobre la ONT, una banda azul marca el equipo (`EQUIPO-…`); sobre el latiguillo y el enchufe, una banda celeste marca lo que es de la casa (`CASA-…`). Abajo, la pregunta que separa las familias: ¿la potencia llega bien a la roseta?* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html#10-diagrama-2))

### Práctica (en la terminal): Cuenta los códigos de un mes de Las Acacias con pandas

Con el código de ejemplo del curso, vas a contar los cierres y las causas de dos meses de órdenes de Las Acacias, a dos niveles (familia y detalle), y a comprobar dos validaciones de cierre. Necesitas Python 3.11 o más nuevo y el proyecto `fsm-ejemplo` instalado como dice su `README.md`. Los comandos van desde la carpeta `fsm-ejemplo`, con el entorno virtual activado. Guarda este script como `codigos.py` en esa carpeta:

```
import pandas as pd

o = pd.read_csv("datos/ordenes.csv", dtype=str, keep_default_na=False)
hechas = o[o["estado_final"] == "completada"]

print("Cierres:")
print(o["codigo_cierre"].replace("", "(abierta)").value_counts())

rep = hechas[hechas["tipo"].isin(["reparacion", "garantia"])].copy()
rep["familia"] = rep["codigo_causa"].str.split("-").str[0]
print("\nReparaciones por familia y código de causa:")
print(rep.groupby(["familia", "codigo_causa"]).size())

# Validaciones de cierre
sin_serial = hechas[(hechas["tipo"] == "instalacion") & (hechas["serial_instalado"] == "")]
sin_causa = rep[rep["codigo_causa"] == ""]
print("\nInstalaciones completadas sin serial:", len(sin_serial))
print("Reparaciones completadas sin código de causa:", len(sin_causa))
```

```
python codigos.py
```

1. Mira la tabla de cierres: cuántas órdenes se completaron, cuántas se cancelaron y por qué.
2. Mira las reparaciones por familia y suma cada familia.
3. Filtra las órdenes con `RED-AVERIA-MASIVA` y mira la fecha de creación (`o[o["codigo_causa"] == "RED-AVERIA-MASIVA"]["creada"]`).

**Qué observar:** ninguna reparación cae en «otros», porque el catálogo no lo tiene, y las dos validaciones dan cero: el generador de datos no deja cerrar una instalación sin serial ni una reparación sin causa, igual que la app de Fibra Ejemplo. Las familias del equipo y de la instalación son las más grandes, casi empatadas, y `SIN-FALLA` aparece en una de cada nueve reparaciones. En `ordenes.csv` no verás `CLIENTE_AUSENTE`, `SIN_ACCESO` ni `FALTA_MATERIAL`: esas visitas vuelven a la agenda y la orden termina con otro código; quedan como `motivo` en `eventos.csv`. Todas las órdenes con `RED-AVERIA-MASIVA` se crearon el domingo 1 de noviembre, el día de la tarjeta 5: con el código bien puesto, excluirlas de la reincidencia es un filtro de una línea.

## Validaciones al cerrar

Un buen catálogo no sirve si el técnico puede cerrar sin usarlo, o usarlo de cualquier manera. Por eso el cierre pasa por **validaciones** (*validation rules*): reglas que la app revisa antes de aceptar el cierre, y que el servidor vuelve a revisar cuando el cierre llega. Estas son las de Fibra Ejemplo:

1. **Sin serial no se cierra una instalación.** Una instalación `COMPLETADA` necesita el serial escaneado, y ese serial tiene que estar en la camioneta de quien cierra (capítulo [Inventario en campo](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)).
2. **Sin medición no se cierra una instalación.** La potencia medida en la roseta tiene que estar en el umbral de aceptación de Fibra Ejemplo, −24 dBm o mejor (capítulo [Medir y activar](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html)).
3. **Sin causa no se cierra una reparación.** Una reparación o garantía `COMPLETADA` necesita un código de causa del catálogo.
4. **Sin foto no se cierra una reparación.** La foto del punto reparado, antes y después. Con causa de la familia «casa del cliente», además, la foto del daño.
5. **Los códigos tienen que ser coherentes.** `COMPLETADA_SIN_FALLA` exige `SIN-FALLA`, y `SIN-FALLA` exige `COMPLETADA_SIN_FALLA`. Un cierre fallido o cancelado no lleva causa, salvo la avería masiva.
6. **Sin prueba no hay cliente ausente.** `CLIENTE_AUSENTE` exige que la app haya registrado la llegada en la casa con la ubicación del teléfono y una llamada al cliente sin respuesta. Así se evita el «cliente ausente» marcado desde la esquina (capítulo [Agenda y capacidad](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)).
7. **Sin serial retirado no se cierra un retiro.** Un retiro `COMPLETADA` necesita la serie del equipo que vuelve; si el cliente no lo entregó, el cierre es `EQUIPO_NO_RECUPERADO`.

Hay dos lugares donde se validan, y conviene tener los dos. **En la app**, las reglas que se pueden revisar sin conexión: campos obligatorios, coherencia entre códigos, rango de la potencia. Así el técnico se entera en la casa, aunque esté en un sótano sin señal (capítulo [La app del técnico](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)). **En el servidor**, las que necesitan datos que el teléfono no tiene: si el serial está de verdad en la camioneta, si la OLT ve esa ONT en el puerto, si la orden ya la cerró otro. El servidor es la última palabra, porque una app vieja o una sincronización tardía pueden dejar pasar lo que la regla no permite.

*Diagrama: **Un cierre validado dos veces.** Tres participantes: la app del técnico, el servidor del FSM y el gestor de OLT; el tiempo corre hacia abajo. ① El técnico aprieta «Cerrar» y la app revisa sola, sin red, los campos obligatorios, la coherencia de los códigos y la potencia: si falla una regla, lo dice en la pantalla y no envía nada. ② Con señal, la app envía el cierre. ③ El servidor revisa que el serial esté en la camioneta del técnico. ④ Le pregunta al gestor de OLT si la ONT con ese serial está en línea en el puerto de la casa. ⑤ El gestor contesta. ⑥ El servidor acepta el cierre o lo devuelve con el motivo, y la app lo muestra. A la derecha, qué reglas viven en cada lugar.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html#10-diagrama-3))

Prueba las reglas tú mismo: intenta cerrar órdenes con datos que faltan.

> **Laboratorio interactivo: Cierre con validaciones**
>
> Elige una orden (una instalación, una reparación o un retiro) y llena el cierre como quieras: código de cierre, código de causa, serial, potencia, foto y llegada registrada. Aprieta «Cerrar» y mira qué regla te detiene y por qué. Encuentra la combinación mínima que la app acepta para cada tipo de orden.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html#10-lab-2

Las validaciones tienen un costo: cada regla es una oportunidad de que el técnico quede trabado en la casa por algo que no puede resolver, como una cámara que no lee la etiqueta o un servidor caído. Por eso cada regla necesita una salida controlada: el escaneo que falla deja teclear el serial dos veces, y la validación contra la OLT que no responde deja cerrar «con observación», para que un supervisor lo revise. Una regla sin salida termina en un técnico que inventa datos para poder irse.

## Cerrar con lo que vuelve al resto

Cuando el servidor acepta el cierre, la orden deja de ser solo del FSM. El cierre es un **evento** (*event*), un aviso de «esto pasó» que el FSM publica una vez y que cada sistema interesado escucha y usa a su manera. En Fibra Ejemplo lo escuchan tres:

- **El CRM** recibe el estado: la reparación de la casa 333 está completada, el servicio volvió. Con eso cierra el caso del cliente y, si corresponde, le manda una encuesta (capítulo [Auditoría de calidad](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html)). La ficha del cliente y sus avisos son del curso [Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html).
- **El inventario** recibe el consumo: el serial instalado, el retirado y los materiales, que mueven el stock de la camioneta y llegan al ERP para valorizarse (capítulo [Inventario en campo](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)).
- **El OSS** recibe el resultado técnico: en una instalación, la serie que quedó en el puerto, que destraba la activación; en una reparación, la causa y la potencia, que el inventario de red guarda con el servicio. El curso [OSS](https://aaramirez.github.io/oss/temario.html) cuenta qué hace la orden de servicio con ese resultado.

*Diagrama: **El evento de cierre y quién lo escucha.** A la izquierda, el FSM publica un solo evento «orden cerrada» con la orden, el código de cierre, el código de causa, los seriales, los materiales y la potencia. En el centro, el bus de eventos lo reparte. A la derecha, tres suscriptores, cada uno con lo que toma del mismo mensaje: el CRM toma el estado y cierra el caso del cliente; el inventario toma los seriales y los materiales, y al final del día manda el consumo al ERP; el OSS toma la serie y la potencia, y destraba la activación o actualiza el servicio. Abajo, la regla: el FSM no llama a cada sistema; publica y cada uno actúa.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html#10-diagrama-4))

Que el cierre sea un evento y no tres llamadas tiene una consecuencia importante: el FSM no necesita saber quién lo escucha. Si mañana el área de calidad quiere recibir cada cierre con causa de la familia «instalación», se suscribe al mismo evento, y nadie toca el FSM. El capítulo [Integraciones](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html) cuenta los identificadores comunes y qué pasa cuando un sistema no responde, y [Construir el núcleo](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html) muestra cómo se publica un evento sin perderlo.

## Cuando el código está mal: corregir y dejar la huella

Por bueno que sea el catálogo, habrá códigos equivocados. El técnico eligió `EQUIPO-ONT-FALLA` y en el taller la ONT funcionó perfecto; la auditoría de fotos muestra que el «latiguillo dañado por el cliente» era un conector mal armado. El dato hay que corregirlo, porque de él dependen la garantía, la reincidencia y el pago al contratista. Pero hay una forma buena y una mala de hacerlo.

La mala es editar el campo y listo. El indicador del mes pasado cambia sin explicación, el contratista ve un descuento que no estaba, y nadie puede reconstruir qué se sabía cuando se tomó cada decisión.

La buena es una **corrección con huella** (*audit trail*): el código original no se borra; se agrega un registro nuevo que dice quién lo corrigió, cuándo, de qué valor a qué valor y por qué, con la evidencia que lo respalda. Fibra Ejemplo pone tres reglas:

- **Ventana para el técnico.** El propio técnico puede corregir su cierre en las primeras 24 horas, por ejemplo si se equivocó de opción. Después, solo un supervisor.
- **Corrección con motivo.** Toda corrección lleva un motivo de una lista corta («resultado del taller», «hallazgo de auditoría», «reclamo del contratista», «error de carga») y una nota.
- **Los indicadores dicen con qué versión se calcularon.** El pago a Cuadrillas del Valle se calcula con los códigos al cierre del mes; una corrección posterior entra en la liquidación siguiente como ajuste, no reescribe la anterior.

Las correcciones son también un dato. Si un técnico tiene muchas correcciones de «equipo» a «instalación» después del taller, está cambiando ONT que no estaban dañadas; si un contratista discute todos los cargos, el catálogo o la evidencia no son claros. El capítulo [Causa raíz y contratistas](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html) muestra cómo el código de cierre se usa, a veces, para esconder la falla.

> **Un caso real.** Un operador FTTH de la región tenía en su FSM un catálogo de más de cien códigos de cierre, heredado de años de pedidos de distintas áreas, con «otros» incluido. «Otros» era el código más usado, y el segundo era «solucionado». Cuando quiso cargar las garantías de mano de obra a sus contratistas, no pudo: no había forma de distinguir una falla de instalación de una del equipo. Rehízo el catálogo en tres semanas con técnicos, supervisores y el área de calidad: menos de veinte códigos de causa en cinco familias, una definición de una línea para cada uno y ningún «otros». Lo probó dos semanas con un grupo de técnicos, ajustó dos definiciones que se confundían y lo publicó con una capacitación de media hora. En el primer trimestre pudo cargar las garantías, descubrió un modelo de ONT que fallaba el doble que los demás y bajó la tasa de «sin falla encontrada» a la mitad.

> **En la práctica.** Si te toca diseñar o revisar un catálogo de códigos, empieza por las preguntas, no por los códigos: escribe las cinco o seis preguntas que la empresa le va a hacer al cierre (¿quién paga?, ¿se excluye de la reincidencia?, ¿se reclama al fabricante?, ¿qué se capacita?) y verifica que cada código ayude a responder al menos una. Un código que no responde ninguna pregunta sobra. Y antes de publicarlo, haz la prueba de los dos técnicos: dales diez casos reales por escrito y mira si eligen lo mismo.

La regla con la que termina este capítulo es la del parte médico: **el código de cierre se diseña pensando en la pregunta que se le va a hacer después: qué falla, dónde y por qué.**

### Pruébate

- **¿Qué diferencia hay entre el código de cierre y el código de causa?**
  Respuesta: El de cierre dice qué pasó con la orden (completada, cliente ausente, cancelada…) y lo lleva toda orden que termina. El de causa dice qué tenía la falla y solo lo llevan las reparaciones y garantías.
- **¿Por qué un catálogo no debería tener la opción «otros»?**
  Respuesta: Porque se llena con todo lo que genera dudas, se vuelve el código más usado y lo que cae ahí no se puede analizar. Sin «otros», cuando falta un código se nota y se agrega.
- **¿Qué ventaja tiene que los códigos de causa sean jerárquicos (`FAMILIA-DETALLE`)?**
  Respuesta: Se puede contar a dos niveles (familias para gerencia, detalles para calidad) y agregar un código nuevo dentro de una familia sin romper los reportes.
- **Una reparación se cierra `COMPLETADA_SIN_FALLA` con la causa `INST-CONECTOR-SUCIO`. ¿Qué regla incumple?**
  Respuesta: La de coherencia: `COMPLETADA_SIN_FALLA` exige la causa `SIN-FALLA`. Si se limpió un conector sucio, el cierre es `COMPLETADA` con `INST-CONECTOR-SUCIO`.
- **¿Por qué la familia «casa del cliente» exige siempre foto?**
  Respuesta: Porque libera de responsabilidad al técnico y al contratista, y por eso es la causa más tentadora para esconder una mala instalación; la foto es la evidencia que permite auditarla.
- **¿Qué tiene que quedar registrado cuando un supervisor corrige un código de causa?**
  Respuesta: Quién lo corrigió, cuándo, el valor anterior y el nuevo, el motivo y la evidencia; el código original no se borra.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la Clasificación Internacional de Enfermedades (CIE) de la OMS y cómo está organizada en capítulos y subcategorías?
   Pista: busca «CIE-11 estructura OMS».
2. ¿Qué es un evento en una arquitectura orientada a eventos y en qué se diferencia de un comando?
   Pista: busca «event vs command event-driven architecture».
3. ¿Qué es el índice kappa de Cohen y cómo mide si dos personas clasifican igual los mismos casos?
   Pista: busca «kappa de Cohen acuerdo entre evaluadores».
4. ¿Qué norma o buena práctica exige guardar una pista de auditoría de los cambios en sistemas financieros?
   Pista: busca «audit trail SOX controles».
5. ¿Qué es la ley de Goodhart y qué tiene que ver con los indicadores que se usan para pagar?
   Pista: busca «ley de Goodhart ejemplos».

### Para saber más

- [OSS, cap. 9: «La fuerza de trabajo en campo»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [«No tengo Internet»: el diagnóstico por capas, capítulo 42 de Cómo funciona un telco](https://aaramirez.github.io/telco/42-no-tengo-internet.html) · lectura
- [Arquitectura de los sistemas de un telco, cap. 7: «Vigilar, atender y reparar»](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html) · lectura
- [CIE-11, la clasificación de enfermedades de la OMS](https://icd.who.int/es) · referencia
