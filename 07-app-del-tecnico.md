---
titulo: "La app del técnico: trabajar sin señal y no perder nada"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 07 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# La app del técnico: trabajar sin señal y no perder nada

*Jorge baja al sótano de un edificio a revisar una caja y el teléfono dice «sin servicio». Tiene que seguir trabajando igual: anotar lo que encuentra, sacar fotos, escanear la ONT y cerrar la orden. Este capítulo muestra cómo está hecha la app que lo acompaña para que nada de eso se pierda.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html.

Son las 9:10 de un martes en Las Acacias. Jorge, técnico propio de Fibra Ejemplo, estaciona frente a la casa 14 de la calle Los Sauces. Es la instalación de Elena Paredes, la primera clienta del barrio: una ONT con número de serie `EJMP0001A2B3` que va a quedar en la posición `0/5/3/1` de la `OLT-NORTE-1`. En la cabina de la camioneta, su teléfono le muestra la orden: el nombre de Elena, la ventana de 9:00 a 12:00, el plan «Hogar 200», la caja `NAP` de su manzana y la lista de pasos que tiene por delante.

La casa de Elena tiene buena cobertura celular, pero la caja de la manzana está en un nicho de concreto donde el teléfono pierde la señal, y la roseta va en un cuarto del fondo con paredes gruesas. Durante la hora que dura la instalación, el teléfono va a estar conectado, desconectado y otra vez conectado varias veces. Jorge no debería notarlo. La app tiene que dejarlo trabajar como si la red no existiera y, cuando la red vuelva, entregarle al servidor todo lo que pasó, en orden y sin repetir nada.

Este capítulo recorre esa app pantalla por pantalla: qué muestra, qué prueba la llegada con geolocalización, cómo se arma un checklist que se adapta, qué se fotografía, cómo firma el cliente y, sobre todo, cómo trabaja sin conexión. Las tripas de esa sincronización (la base de datos del teléfono, los conflictos y las pruebas) están en el [capítulo 18](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html); aquí se ve lo que vive el técnico.

## La libreta del inspector

> **Imagínalo así.** Piensa en un inspector de obras de los de antes. Sale de la oficina con una carpeta: la lista de obras del día, los planos y un formulario por obra con las preguntas que tiene que responder. En cada obra anota lo que ve, con fecha y hora, pega una foto instantánea, y le pide al encargado que firme al pie. No llama a la oficina para cada anotación: la libreta funciona igual en un sótano que en una azotea. Al volver, entrega las hojas en orden y alguien las pasa al archivo. Si una hoja dice «obra 12, 10:15, viga fisurada», al archivo le importa que la viga estaba fisurada a las 10:15, no que la hoja llegó a las 17:00.

La app del técnico es esa libreta, con tres mejoras. La primera: las hojas llegan solas al archivo apenas hay señal, sin esperar al final del día. La segunda: el formulario cambia según lo que el inspector responde, para no preguntarle por la viga si ya dijo que la obra no tiene vigas. La tercera: la libreta sabe dónde está y qué hora es, y lo anota sola.

En el mercado se le dice **app móvil de campo** (*field service mobile app*) y es una de las dos mitades de todo **FSM** (*Field Service Management*, gestión de servicio en campo): la otra es la consola del despacho que viste en el [capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html). Las plataformas comerciales la traen incluida (la app de Salesforce Field Service, la de ServiceNow Field Service Management, la de Dynamics 365 Field Service, la de Oracle Field Service), y las abiertas también: Odoo Field Service tiene su versión móvil y ERPNext se usa desde el navegador del teléfono. Todas resuelven los mismos problemas que este capítulo.

## El día en el teléfono

Cuando Jorge abre la app a las 8:30, lo primero que ve es **su día**: las órdenes que el despacho le asignó, en el orden en que conviene visitarlas, con la ruta que calculó el sistema ([capítulo 6](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html)). Cada orden muestra lo mínimo para decidir: el tipo (instalación, reparación, retiro), la dirección, la ventana prometida al cliente y un color que dice si va a tiempo.

*Diagrama: **Tres pantallas de la app de Jorge.** A la izquierda, el día: cinco órdenes en orden de visita, cada una con su tipo, dirección, ventana y un punto de color (verde a tiempo, naranja justo, gris pendiente), y abajo la barra de estado de la sincronización. En el centro, la orden de Elena abierta: cliente, dirección con botón de mapa, ventana, plan «Hogar 200», caja NAP y puerto, la ONT prevista y los materiales. A la derecha, el checklist de la instalación, con los pasos hechos marcados, el paso actual resaltado y los obligatorios con un asterisco. Arriba de cada pantalla, el indicador de red: con señal o sin señal, y cuántos cambios esperan para subir.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html#07-diagrama-1))

Al abrir una orden aparece todo lo que el técnico necesita para hacer el trabajo sin llamar a nadie:

- **Datos del cliente**: nombre, teléfono, dirección con sus coordenadas y un botón que abre la navegación, más las notas que dejó el agente al agendar («portón verde, tocar fuerte»).
- **Datos del servicio**: el plan contratado, la caja NAP y el puerto donde va la acometida, la posición esperada en la OLT y el equipo previsto. Para Elena: `NAP` de su manzana, `0/5/3/1`, ONT de la marca A.
- **Historia de la casa**: las visitas anteriores con su código de cierre y sus mediciones. En una instalación nueva está vacía; en una reparación es lo primero que conviene mirar ([capítulo 8](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html)).
- **Materiales previstos**: la ONT, el cable de acometida, la roseta y los conectores que la orden espera que use, que salen de su camioneta ([capítulo 9](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)).

Fíjate en lo que **no** aparece: la factura del cliente, sus reclamos comerciales, su número de tarjeta. La app muestra solo lo que el trabajo necesita. Es una regla de privacidad, pero también de diseño: cada dato que se baja al teléfono es un dato que puede perderse con el teléfono.

Toda esa información se baja **antes** de salir. Al abrir la app con buena señal, el teléfono descarga las órdenes del día con sus datos y sus checklists, y las guarda en una **base de datos local** (*local database*), un archivo dentro del propio teléfono. Si después, en el sótano, Jorge abre la orden, la app no le pregunta nada al servidor: lee su copia. Es lo que se llama diseño **primero sin conexión** (*offline-first*), y es la decisión que más condiciona todo lo demás.

## Llegada y salida con geolocalización

Cuando Jorge sale hacia la casa de Elena, toca «En camino». La orden cambia de estado ([capítulo 3](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html)) y el FSM calcula la **hora estimada de llegada** (*estimated time of arrival*, **ETA**) con la posición del teléfono y la ruta. Esa hora es la que el **CRM** (*Customer Relationship Management*, gestión de la relación con el cliente) usa para mandarle a Elena el aviso «Jorge va en camino, llega cerca de las 9:10» ([capítulo 16](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html)).

Para saber dónde está el teléfono, la app usa el **GPS** (*Global Positioning System*, sistema de posicionamiento global), el sistema de satélites que da la posición, ayudado por las antenas celulares y las redes Wi-Fi cercanas cuando el cielo no se ve. El resultado nunca es un punto exacto: es un punto con una **precisión** (*accuracy*), un radio que puede ser de 5 metros en la calle y de 50 o más dentro de una casa.

Al llegar, la app compara la posición con las coordenadas de la casa. Si el teléfono entra en un círculo de, por ejemplo, 100 metros alrededor de la dirección, una **geocerca** (*geofence*), la app propone «¿Llegaste a la casa de Elena?». Jorge confirma con un toque y la orden pasa a «en sitio». Al terminar, lo mismo al revés: la salida queda registrada con su hora y su posición.

*Diagrama: **La llegada, de la camioneta al aviso.** Cuatro participantes: la app de Jorge, el FSM, el CRM y el teléfono de Elena. ① Jorge toca «En camino»; la app manda el cambio de estado con su posición. ② El FSM calcula la hora estimada con la ruta. ③ El FSM publica el evento y ④ el CRM le manda a Elena el aviso con la hora. ⑤ El teléfono de Jorge entra en la geocerca de 100 m de la casa y la app propone la llegada. ⑥ Jorge confirma; la app manda «en sitio» con la hora del teléfono, la posición y su precisión. ⑦ El FSM la guarda y para el reloj de cumplimiento de cita. A la derecha, las fases: en camino, llegada y registro.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html#07-diagrama-2))

### Lo que prueba y lo que no

La marca de llegada sirve para tres cosas: medir si el técnico cumplió la ventana prometida ([capítulo 15](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html)), dar al cliente un aviso más preciso y, si hay un reclamo, mostrar que el técnico estuvo en la puerta. Pero tiene límites que conviene conocer antes de usarla como prueba:

- **Prueba que el teléfono estuvo cerca**, no que el técnico entró ni que hizo el trabajo. Para eso están las fotos, las mediciones y la firma.
- **La precisión cambia.** Un punto a 80 metros de la casa con 60 metros de precisión no dice «no llegó»: dice «no sabemos». Por eso la app guarda la precisión junto con la posición, y el sistema no rechaza una llegada solo por un punto impreciso.
- **La posición se puede falsear.** Hay aplicaciones que le dicen al teléfono que está en otro lugar. Los sistemas serios lo detectan en parte (el sistema operativo marca las posiciones simuladas) y lo cruzan con otras señales: la hora de la medición de potencia, la ONT que apareció en la OLT, la foto de la roseta.

### La privacidad del técnico

Que la app sepa dónde está el técnico tiene un costo para él. Un sistema que sigue la posición todo el día, también en el almuerzo y en el camino a casa, es vigilancia, y en muchos países la ley pone condiciones: decir qué se recoge y para qué, recoger solo durante el turno y solo lo necesario, y guardarlo un tiempo limitado. Los detalles de esas reglas están en el curso [Protección de datos](https://aaramirez.github.io/proteccion-de-datos/temario.html). La práctica sana en un FSM es simple: la posición se usa para las marcas de estado de la orden y para la hora estimada, se deja de tomar al cerrar el turno y el técnico sabe cuándo se está tomando.

## Checklist guiado por tipo de orden

Con Jorge en la puerta, la app abre el **checklist** (lista de verificación) de la orden. No es una lista fija: es la plantilla del tipo de orden ([capítulo 2](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html)). Una instalación tiene unos quince pasos; un retiro, cinco; una reparación, los que hagan falta según lo que se encuentre.

Los pasos de una instalación de Fibra Ejemplo, resumidos:

1. Confirmar con el cliente dónde va la roseta y la ONT.
2. Revisar la caja NAP: foto del puerto libre antes de conectar.
3. Tender la acometida y fijarla.
4. Instalar la roseta; inspeccionar y limpiar el conector.
5. Medir la potencia en la roseta ([capítulo 8](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html)).
6. Escanear el número de serie de la ONT.
7. Conectar la ONT y esperar la activación.
8. Prueba de velocidad por cable.
9. Foto de la instalación terminada.
10. Explicar el Wi-Fi al cliente y pedir su firma.

Hay dos clases de paso. Los **obligatorios** no dejan cerrar la orden si faltan: sin la potencia medida y sin el serial escaneado no hay cierre posible, porque son los datos que el resto del operador necesita (el inventario, la activación, la próxima reparación). Los **condicionales** solo aparecen si una respuesta anterior los pide: si Jorge responde que la caja NAP está dañada, aparece «foto del daño» y «¿se puede seguir?»; si responde que no, la orden se desvía a «fallida» con su motivo ([capítulo 3](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html)).

En una reparación esa ramificación es la regla. La primera pregunta es qué luces muestra la ONT, y cada respuesta abre un camino distinto: con la luz **LOS** (*Loss of Signal*, pérdida de señal) en rojo, el siguiente paso es medir la potencia en la roseta; con la luz PON parpadeando, mirar en la app si la OLT ve la ONT; con todo en verde, probar la velocidad por cable. Así es como un checklist guía al técnico sin obligarlo a responder treinta preguntas que no aplican.

> **Laboratorio interactivo: Checklist que se adapta**
>
> Responde el checklist de una reparación en una casa de Las Acacias. Elige lo que encuentras en cada paso y mira cómo aparecen y desaparecen los pasos siguientes, cuántas fotos se vuelven obligatorias y qué código de cierre propone la app al final. Prueba el caso de Carmen (casa 214): luz roja a los tres meses.
>
> Plantilla de ejemplo de Fibra Ejemplo. Umbral de aceptación: −24 dBm medidos en la roseta; rango de la ONT clase B+: −8 a −27 dBm. Toca una respuesta ya dada para cambiarla: los pasos siguientes se rehacen.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html#07-lab-2

Detrás del checklist hay una estructura de datos sencilla: cada paso tiene un identificador, una pregunta, el tipo de respuesta (sí o no, una opción de una lista, un número, una foto, un código escaneado), si es obligatorio y una **condición** que dice cuándo se muestra («solo si `luces = LOS`»). La plantilla es un archivo que el área de calidad cambia sin tocar la app: agregar un paso es editar la plantilla y publicarla, y los teléfonos la reciben en la próxima sincronización. Por eso cada respuesta guardada lleva también la **versión de la plantilla** con que se respondió, para que una auditoría de dentro de seis meses sepa qué preguntas se le hicieron al técnico ([capítulo 11](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html)).

## Fotos y evidencias

Una orden cerrada es una afirmación: «la instalación quedó bien». Las **evidencias** (*evidence*) son lo que la respalda, y la más usada es la foto. Fibra Ejemplo pide, en una instalación, cuatro fotos obligatorias: el puerto de la caja NAP antes de conectar, el mismo puerto con la acometida conectada y rotulada, la roseta instalada y la ONT en su lugar con las luces visibles.

Cada foto tiene que responder una pregunta concreta de una auditoría. «Foto de la instalación» no sirve; «foto del puerto 3 de la caja con la etiqueta de la acometida legible» sí. Si el auditor no puede contestar su pregunta mirando la foto, la foto no es evidencia ([capítulo 11](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html)).

### Los metadatos

Una foto de la app no es solo una imagen: lleva **metadatos** (*metadata*), datos sobre el dato. Algunos los escribe la cámara en el propio archivo, en el formato **EXIF** (*Exchangeable Image File Format*, formato de archivo de imagen intercambiable): la fecha y hora, el modelo del teléfono y, si está permitido, la posición. Otros los agrega la app aparte, en la base de datos: la orden, el paso del checklist al que corresponde, el técnico y una **huella digital** (*hash*), un número calculado a partir de los bytes de la imagen que cambia si alguien la edita después.

*Diagrama: **Una foto de evidencia, por dentro.** A la izquierda, la imagen del puerto de la caja NAP. En el centro, sus metadatos en dos grupos: los que escribe la cámara en el archivo (EXIF: fecha y hora, posición, modelo del teléfono, tamaño en píxeles) y los que agrega la app (orden, paso «puerto NAP conectado», técnico, versión de la plantilla, huella SHA-256). A la derecha, el peso: 3,8 MB tal como sale de la cámara de 12 megapíxeles y unos 350 KB después de que la app la reduce a 1.600 píxeles de lado, suficiente para leer una etiqueta. Abajo, una regla: la foto se toma desde la app, no se elige de la galería.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html#07-diagrama-3))

Dos reglas evitan casi todos los problemas con las fotos:

- **La foto se toma desde la app, no se elige de la galería.** Así la hora y la posición son las del momento, y nadie puede subir la foto de la instalación del vecino o de la semana pasada.
- **La app la reduce antes de guardarla.** Una foto de un teléfono moderno pesa entre 3 y 5 MB. Para leer una etiqueta alcanza con 1.600 píxeles de lado y una compresión moderada, unos 300 a 400 KB. Con cuatro fotos por instalación y cuatro instalaciones al día, la diferencia es de unos 60 MB contra 6 MB diarios por técnico: datos móviles, batería y, sobre todo, tiempo de espera cuando la señal es débil.

### Práctica (en la terminal): Mira los metadatos de una foto de tu teléfono

Vas a leer con Python los metadatos EXIF de una foto que tomaste tú. Necesitas Python 3 y la biblioteca **Pillow**, que lee imágenes. Copia una foto de tu teléfono a tu computadora (envíatela por correo o pásala por cable; algunas aplicaciones de mensajería borran los metadatos al enviar) y guárdala como `foto.jpg` en la carpeta donde abres la terminal.

```
# Windows
py -m pip install pillow
py -c "from PIL import Image, ExifTags; im=Image.open('foto.jpg'); e=im.getexif(); print(im.size); [print(ExifTags.TAGS.get(k,k), v) for k,v in e.items()]; print('GPS:', dict(e.get_ifd(0x8825)))"

# macOS y Linux
python3 -m pip install pillow
python3 -c "from PIL import Image, ExifTags; im=Image.open('foto.jpg'); e=im.getexif(); print(im.size); [print(ExifTags.TAGS.get(k,k), v) for k,v in e.items()]; print('GPS:', dict(e.get_ifd(0x8825)))"
```

1. Mira la primera línea: el tamaño en píxeles. Compáralo con el peso del archivo que muestra tu explorador de archivos.
2. Busca `DateTime` y `Model`: la hora en que se tomó y el teléfono que la tomó.
3. Mira la línea `GPS:`. Si tu teléfono guarda la posición en las fotos, verás un diccionario con números; si no, aparece vacío.

**Qué observar:** una foto común guarda mucho más que la imagen: la hora, el teléfono y, a veces, el lugar exacto donde la tomaste. Eso es lo que hace útil una foto como evidencia de una visita, y también lo que obliga a cuidarla: una foto con posición dice dónde vive el cliente. Si la línea `GPS:` sale vacía, tu teléfono tiene apagada la ubicación de la cámara o la aplicación con que la enviaste la borró, que es justo lo que una app de campo no puede permitir.

## Firma del cliente y conformidad

Al final de la instalación, Jorge le muestra a Elena un resumen en la pantalla: qué se instaló (la ONT y su serial, la roseta, los metros de acometida), la velocidad medida por cable y un recordatorio de cómo conectarse al Wi-Fi. Elena firma con el dedo sobre el vidrio.

Esa **firma digitalizada** (*captured signature*) es una imagen del trazo, guardada junto con la hora, la posición y el resumen que se le mostró. No es una **firma electrónica avanzada** (*advanced electronic signature*), la que usa certificados y tiene el mismo valor legal que una firma en papel; es una **conformidad** (*acknowledgement*): la prueba de que el cliente vio el resultado y no objetó nada en ese momento. Para un reclamo posterior («el técnico nunca vino»), alcanza; para un contrato, no.

Dos detalles de diseño que importan:

- **El cliente firma lo que ve.** La app guarda el resumen exacto que mostró, con la versión del texto, y no solo la imagen de la firma. Una firma sin el documento que la acompaña no prueba nada.
- **Hay un camino cuando el cliente no puede firmar.** Si el cliente no está (un retiro en una casa vacía) o no quiere firmar, la app pide el motivo y, en su lugar, una foto de la fachada o el nombre de quien recibió. El cierre no se bloquea, pero queda marcado para que calidad lo revise.

Algunos operadores reemplazan la firma por un código de un solo uso que el cliente recibe por mensaje y le dicta al técnico, o por una encuesta de satisfacción que llega al terminar. Cada uno tiene su costo: el código necesita que el cliente tenga el teléfono a mano; la encuesta llega tarde para resolver nada en el lugar.

## Sin conexión: guardar primero, sincronizar después

Ahora el centro del capítulo. Mientras Jorge trabaja, la señal va y viene. La app tiene que tratar cada acción del técnico (confirmar la llegada, responder un paso, sacar una foto, escanear un serial, cerrar) de la misma manera, con o sin red:

1. **Guardar en el teléfono.** La acción se escribe en la base de datos local, con la hora del teléfono, y la pantalla avanza. Jorge nunca espera al servidor.
2. **Anotar el cambio en una cola.** Además, la app agrega un registro a una **cola de cambios pendientes** (*outbox*, bandeja de salida): «a las 9:45, orden de Elena, paso 5, potencia −21,3 dBm». La cola respeta el orden en que pasaron las cosas.
3. **Enviar cuando haya señal.** Un proceso en segundo plano mira la red. Cuando hay conexión, toma el primer registro de la cola, lo manda, espera la confirmación del servidor y recién entonces lo borra de la cola. Después, el siguiente.

*Diagrama: **Guardar primero, sincronizar después.** Tres participantes: Jorge, la app (con su base local y su cola) y el servidor del FSM. Arriba, sin señal: ① Jorge mide la potencia, ② la app la guarda en la base local y ③ la anota en la cola; ④ Jorge escanea el serial y la app hace lo mismo; la pantalla avanza en cada paso. Abajo, vuelve la señal: ⑤ la app manda el primer cambio con su identificador y la hora en que pasó; ⑥ el servidor lo guarda y confirma; ⑦ la app lo borra de la cola y manda el siguiente; ⑧ al final baja lo que cambió en el servidor mientras estaba sin señal, por ejemplo una orden nueva. Las fotos van al final, por partes. A la derecha, las fases: trabajo sin señal, subida en orden y bajada.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html#07-diagrama-4))

Tres decisiones hacen que esto funcione sin perder ni duplicar nada:

**Cada cambio tiene un identificador propio.** La app le pone a cada registro de la cola un identificador único que genera el teléfono. Si el servidor guardó el cambio pero la confirmación se perdió en el camino (pasa a menudo con señal débil), la app lo vuelve a mandar, el servidor reconoce el identificador y contesta «ya lo tengo» sin guardarlo dos veces. Esa propiedad se llama **idempotencia** (*idempotency*) y se construye en el [capítulo 17](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html).

**La hora que manda es la del momento, no la de llegada.** Cada cambio viaja con la hora en que Jorge lo hizo. Si el cierre llega al servidor a las 11:20 porque el teléfono estuvo una hora sin señal, la orden se cerró a las 10:20, que es lo que miden los indicadores. Como el reloj del teléfono puede estar mal, la app guarda también la diferencia entre su reloj y el del servidor en la última sincronización, y el servidor la usa para corregir.

**Lo liviano primero, lo pesado después.** La cola manda primero los cambios de estado y los datos (unos cientos de bytes cada uno) y deja las fotos para el final, divididas en partes que se pueden retomar si la señal se corta a la mitad. Así, con una señal débil de un minuto, el despacho ya sabe que la orden se cerró y con qué serial, aunque las fotos tarden media hora más en subir. El servidor marca la orden como «cerrada, evidencias pendientes» hasta que llegan todas.

> **Laboratorio interactivo: Cierra sin señal**
>
> Apaga la señal y completa la instalación de Elena en la app simulada: llegada, checklist, potencia, serial, fotos, firma y cierre. Mira cómo crece la cola de cambios pendientes y qué ve el despacho mientras tanto. Después enciende la señal, elige si es buena o débil, y mira qué se sincroniza primero, qué hora queda registrada en el servidor y cuánto tardan las fotos.
>
> Tamaños de ejemplo: un cambio de estado o un dato pesa menos de 1 KB; una foto reducida, unos 350 KB. La señal débil es de 2 KB/s, como en un subsuelo con apenas una barra. El reloj de la simulación corre más rápido que el real.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html#07-lab-1

### Lo que se baja

La sincronización tiene dos sentidos. Además de subir lo que hizo el técnico, la app baja lo que cambió en el servidor: una orden nueva que el despacho le asignó a media mañana, una cita que el cliente reprogramó, una plantilla de checklist actualizada. Si la app está sin señal, Jorge no se entera de esos cambios hasta que vuelva la red, y eso tiene consecuencias. El despachador no puede contar con que un técnico sin señal vio la urgencia que le asignó; por eso la consola del despacho muestra la hora de la última sincronización de cada teléfono ([capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html)), y una urgencia a un técnico que no sincroniza desde hace veinte minutos se confirma por teléfono.

El caso difícil es cuando los dos lados cambiaron lo mismo: el despachador reasigna a Marta la orden que Jorge ya está cerrando sin señal. Las reglas para resolver ese **conflicto** (*conflict*) son tema del [capítulo 18](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html).

> **Un caso real.** Un operador FTTH de la región lanzó una app de campo que guardaba todo en el servidor y mostraba una rueda girando mientras esperaba la respuesta. En la ciudad funcionaba. En los barrios con poca cobertura y en los edificios con cajas en el subsuelo, los técnicos esperaban, la app daba error, y terminaban anotando en papel para cargar todo por la noche desde su casa. Los indicadores de cumplimiento de cita se volvieron inútiles, porque las horas de cierre eran las de la noche. La segunda versión guardaba primero en el teléfono y subía después, con la hora del momento. Las horas de cierre volvieron a ser creíbles y el papel desapareció en un mes. La lección: si la app hace esperar al técnico, el técnico encuentra otra forma de trabajar, y los datos pagan.

## Botones de ayuda: llamar, pedir soporte remoto, escalar

Hay momentos en que el técnico no puede resolver solo, y la app tiene que hacer que pedir ayuda sea más fácil que improvisar. Tres botones cubren casi todo:

- **Llamar al despacho.** Abre una llamada con Ismael, el despachador de la central Norte, y le muestra en su consola qué orden tiene abierta el técnico. Sirve para lo que no es técnico: el cliente no está, la dirección no existe, hace falta otra cuadrilla con escalera grande.
- **Pedir soporte remoto.** Abre un pedido al segundo nivel técnico (el NOC o la oficina de altas) con los datos ya cargados: la orden, el serial escaneado, la potencia medida y el estado que la OLT ve de esa ONT. Quien atiende no tiene que preguntar «¿qué serial es?»; puede mirar el gestor de OLT o el ACS y responder. La activación desde la app y lo que pasa cuando falla están en el [capítulo 8](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html).
- **Escalar.** Cuando el problema no es de esta casa (la caja NAP sin luz, un cable cortado en la calle), el técnico lo marca y la app crea un pedido para otra área, con fotos y posición. El ticket técnico y la avería masiva viven en el **NMS** y el sistema de tickets ([curso NMS](https://aaramirez.github.io/nms/temario.html)); el FSM solo entrega el hallazgo y, si hace falta, recibe una orden nueva para la cuadrilla de planta.

Un cuarto botón, menos visible, es de seguridad: el de **emergencia**, para un técnico que sufre un accidente o se siente amenazado. Manda la posición al supervisor y llama a un número fijo. Ojalá nunca se use; tiene que estar a un toque.

Cada uno de estos botones deja rastro en la orden: quién pidió ayuda, a qué hora y qué se le respondió. Ese rastro es lo que después permite medir cuánto tiempo pierden los técnicos esperando al segundo nivel, uno de los costos escondidos que aparecen en el [capítulo 15](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html).

> **En la práctica.** Para alguien de atención, la app del técnico es la fuente de las respuestas que el cliente pide por teléfono. «¿Dónde está el técnico?»: la hora estimada viene de la app. «El técnico dice que no estaba en casa»: la llegada tiene hora, posición y, si la política lo pide, una foto de la fachada. «Me instalaron mal»: la orden tiene la potencia medida, el serial y la foto de la roseta. Antes de prometerle algo a un cliente, conviene mirar la orden cerrada: la mitad de las veces la respuesta ya está ahí. Y si la orden figura «cerrada, evidencias pendientes», el trabajo está hecho y las fotos todavía están subiendo desde el teléfono del técnico.

Cuando Jorge sale de la casa de Elena, a las 10:15, su teléfono tiene señal otra vez y la cola está vacía: la llegada, los quince pasos, la potencia, el serial, las cuatro fotos, la firma y el cierre ya están en el servidor, cada uno con la hora en que pasó. Ni Jorge ni Ismael tuvieron que pensar en la señal. La idea que ordena todo el capítulo es esta: **la app trabaja primero en el teléfono y después en el servidor; el técnico nunca espera a la señal para seguir trabajando.**

### Pruébate

- **¿Qué significa que una app sea «primero sin conexión»?**
  Respuesta: Que guarda cada acción del técnico en una base de datos del propio teléfono y avanza sin esperar al servidor; la sincronización con el servidor ocurre después, en segundo plano, cuando hay señal.
- **La llegada de un técnico quedó registrada a 80 m de la casa con una precisión de 60 m. ¿Prueba que no llegó?**
  Respuesta: No. Con esa precisión, el teléfono pudo estar en la puerta. La posición prueba cercanía con un margen; para probar el trabajo están las fotos, las mediciones y la firma.
- **¿Por qué cada cambio de la cola lleva un identificador generado por el teléfono?**
  Respuesta: Para que, si el servidor guardó un cambio pero la confirmación se perdió y la app lo reenvía, el servidor lo reconozca y no lo guarde dos veces (idempotencia).
- **Un técnico cierra una orden a las 10:20 sin señal y el cierre llega al servidor a las 11:20. ¿Qué hora debe quedar como hora de cierre y por qué?**
  Respuesta: Las 10:20, la hora en que pasó. Los indicadores miden el trabajo, no la cobertura celular; por eso cada cambio viaja con la hora del momento (corregida por la diferencia de reloj del teléfono).
- **¿Por qué la cola sube primero los cambios de estado y deja las fotos para el final?**
  Respuesta: Porque los cambios pesan cientos de bytes y las fotos cientos de kilobytes: con poca señal, el despacho se entera rápido del cierre y del serial, y las fotos suben después por partes.
- **¿Qué diferencia hay entre la firma del cliente en la app y una firma electrónica avanzada?**
  Respuesta: La de la app es una imagen del trazo con hora, posición y el resumen mostrado: prueba conformidad con la visita. La avanzada usa certificados digitales y tiene el valor legal de una firma en papel.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo combina un teléfono el GPS, las antenas celulares y las redes Wi-Fi para calcular su posición dentro de una casa, y por qué la precisión empeora bajo techo?
   Pista: busca «A-GPS» y «posicionamiento por Wi-Fi».
2. ¿Qué es una función hash como SHA-256 y por qué dos imágenes casi iguales dan huellas completamente distintas?
   Pista: busca «efecto avalancha función hash».
3. ¿Cómo sabe el sistema operativo de un teléfono que una posición es simulada, y qué puede ver una app de eso?
   Pista: busca «mock location Android isFromMockProvider».
4. ¿Qué exige la ley de tu país para que una empresa pueda registrar la ubicación de sus empleados durante el turno?
   Pista: busca la ley de protección de datos personales de tu país y «geolocalización de trabajadores».
5. ¿Cómo comprime una foto el formato JPEG y por qué el formato HEIC de algunos teléfonos pesa menos con la misma calidad?
   Pista: busca «compresión JPEG transformada del coseno» y «HEIF».

### Para saber más

- [Offline-first: qué es y cómo se diseña (web.dev, inglés)](https://web.dev/articles/offline-cookbook) · lectura
- [Metadatos EXIF: especificación y campos (Library of Congress, inglés)](https://www.loc.gov/preservation/digital/formats/fdd/fdd000146.shtml) · referencia
- [Pillow: leer metadatos de imágenes (documentación, inglés)](https://pillow.readthedocs.io/en/stable/reference/ExifTags.html) · referencia
- [La fuerza de trabajo en campo, capítulo 9 de «OSS»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
