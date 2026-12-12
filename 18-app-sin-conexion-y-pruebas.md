---
titulo: "La app sin conexión por dentro, las pruebas y la puesta en marcha"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 18 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# La app sin conexión por dentro, las pruebas y la puesta en marcha

*Una app de campo se prueba en un sótano, no en la oficina. Este capítulo abre la app del técnico por dentro: la base de datos del teléfono, la cola de cambios, el orden en que se sincroniza, los conflictos cuando el despacho y la calle cambian lo mismo y las fotos que suben por partes. Después muestra cómo se prueba un FSM con la red cayéndose y cómo se pone en marcha sin detener la calle.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html.

Martes, 10:20. Jorge termina la instalación de Elena, en la casa 14 de la calle Los Sauces, y aprieta «Cerrar». Su teléfono no tiene señal desde las 9:40: la casa tiene paredes gruesas y el router recién instalado todavía no está activo. La app no se queja: guarda el cierre, la potencia, las fotos y la firma, y muestra «3 cambios pendientes». A las 10:35, en la central Norte, Ismael ve en su consola que Jorge no da señales desde hace casi una hora y que la orden sigue «en sitio». Como Marta está libre cerca, se la reasigna. A las 11:20, Jorge sale a la calle, el teléfono encuentra señal y sube el cierre de una orden que, para el servidor, ya no es suya.

El capítulo [«La app del técnico»](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html) contó esa app desde la mano de Jorge: guardar primero, sincronizar después. Este capítulo la abre por dentro para responder lo que quedó pendiente: qué guarda el teléfono, en qué orden sincroniza, quién gana cuando el despacho y la calle cambian lo mismo, cómo suben las fotos sin duplicarse, cómo se prueba todo eso y cómo se pone en marcha un FSM nuevo sin que la calle se detenga. Las secciones con código están marcadas y se pueden saltar.

> **Imagínalo así.** Piensa en dos personas que llevan la misma agenda de papel, una en la oficina y otra en la calle, y la comparan cada tanto por teléfono. Cada una anota lo suyo sin esperar a la otra. Cuando hablan, se leen lo que cambió desde la última llamada, en orden. Casi siempre no hay nada que discutir. Pero a veces las dos anotaron algo distinto en la misma línea, y para ese caso tienen que haber acordado antes una regla: quién manda en qué.

## La base de datos en el teléfono y la cola de cambios pendientes

Una app **primero sin conexión** (*offline-first*) es la que nunca espera a la red para avanzar: cada pantalla lee y escribe en una base de datos del propio teléfono, y un componente aparte, el **motor de sincronización** (*sync engine*), se encarga de hablar con el servidor cuando puede. Es la regla de la libreta del capítulo 7 convertida en arquitectura.

Adentro del teléfono hay tres piezas:

- **La base local.** Casi siempre **SQLite**, la misma base de un solo archivo que usa el núcleo del capítulo anterior, que viene incluida en Android y en iOS; los marcos de programación la envuelven con nombres propios, como Room en Android o Core Data en iOS, y una app web instalable usa **IndexedDB**, la base del navegador. Guarda una copia **del día de ese técnico**, no de todo el FSM: sus órdenes, los datos de los clientes y servicios de esas órdenes (el puerto, la caja, la ONT prevista), los catálogos de códigos y materiales, las plantillas de checklist con su versión y el stock de su camioneta. Guardar solo lo necesario importa por espacio y, sobre todo, por privacidad: un teléfono se pierde, y el curso [Protección de datos](https://aaramirez.github.io/proteccion-de-datos/temario.html) explica por qué no debería llevar los datos de mil clientes.
- **La cola de cambios pendientes.** Cada cosa que el técnico hace se guarda dos veces: en la base local, para que la pantalla avance, y como una fila en una cola, para que el servidor se entere después. Es la bandeja de salida del capítulo anterior, ahora del lado del teléfono, con las mismas reglas: cada cambio con su identificador único, la hora en que pasó y la **versión** de la orden sobre la que se hizo.
- **Las fotos y la firma**, como archivos aparte, cada uno con su huella, porque pesan cien veces más que todo lo demás junto.

El curso [Aplicaciones móviles](https://aaramirez.github.io/aplicaciones-moviles/temario.html) enseña a programar cada pieza en cada plataforma; aquí importa la idea: **las pantallas nunca hablan con la red**. Solo el motor lo hace, y por eso la app se comporta igual con señal y sin ella.

*Diagrama: **La app del técnico por dentro.** A la izquierda, el teléfono en capas: las pantallas, que solo leen y escriben en la base local; la base local con la copia del día y la última versión que vio del servidor; al lado, la cola de cambios pendientes, numerados, y la carpeta de fotos y firma; abajo, el motor de sincronización, el único que habla con la red. A la derecha, el servidor del FSM con la API, la base y la bandeja de salida del capítulo 17. Entre los dos, una red que a veces está y a veces no.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html#18-diagrama-1))

## Sincronizar: qué se baja, qué se sube y en qué orden

Cuando vuelve la señal, el motor hace siempre lo mismo, en el mismo orden:

1. **Sube la cola, en orden.** Primero el cambio más viejo. Cada uno viaja con su identificador, la hora real en que pasó y la versión base de la orden. El servidor lo aplica, sube la versión de la orden y confirma; el motor lo borra de la cola y manda el siguiente. Si la confirmación se pierde, el motor reintenta con el mismo identificador y el servidor contesta «ya lo tengo»: la idempotencia del capítulo 17. Si un cambio choca con otro, el servidor lo dice, y eso es la sección siguiente.
2. **Baja lo que cambió desde la última vez.** El motor no pide «todas mis órdenes»: pide «lo que cambió desde la versión 812», el último número que vio. El servidor contesta solo con lo nuevo (una orden asignada a media mañana, una cita reprogramada, una plantilla de checklist actualizada) y con el número actual, que el motor anota para la próxima vez. A esa forma de pedir se le dice **sincronización incremental** (*delta sync*), y es la que hace que una sincronización con señal débil dure segundos y no minutos.
3. **Sube las fotos**, al final y por partes.

¿Por qué primero subir y después bajar? Porque así el servidor decide los conflictos con lo que hizo el técnico ya adentro, y lo que el motor baja después ya trae el resultado de esa decisión. Si bajara primero, la app podría mostrarle a Jorge una orden reasignada a Marta segundos antes de que su propio cierre la devolviera a su nombre.

*Diagrama: **Una sincronización completa.** Tres participantes: la base local con su cola, el motor de sincronización y la API del FSM. En «subir» (① a ④), el motor toma el cambio más viejo, lo manda con su identificador, la hora real y la versión base, recibe la versión nueva (o un conflicto) y lo borra de la cola; repite hasta vaciarla. En «bajar» (⑤ a ⑦), pide lo que cambió desde la versión 812, recibe una orden nueva, una cita movida y una plantilla, y anota la versión 830. En «fotos» (⑧), sube las fotos por partes. A la derecha, la razón del orden: lo que hizo el técnico entra primero.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html#18-diagrama-2))

*Sección con código.* Así se ve, en pocas líneas de Python, el corazón del motor: subir la cola en orden y no borrar nada hasta que el servidor confirme.

```
def subir_cola(conexion, api):
    for cambio in conexion.execute(
            "SELECT id, orden, tipo, datos, momento, version_base "
            "FROM cola ORDER BY rowid"):
        respuesta = api.enviar(cambio)          # puede fallar: se reintenta luego
        if respuesta.ok or respuesta.ya_lo_tenia:
            conexion.execute("DELETE FROM cola WHERE id = ?", (cambio.id,))
            conexion.commit()
        elif respuesta.conflicto:
            resolver(conexion, cambio, respuesta)  # la regla de la sección siguiente
        else:
            break                                # sin red: se sigue en la próxima
```

Fíjate en el `break`: si un cambio no se pudo mandar, el motor no salta al siguiente. Mandar el cierre antes que la llegada daría al servidor una historia imposible, que la máquina de estados del capítulo 17 rechazaría con razón.

## Conflictos: el despacho reasigna la orden que el técnico ya está cerrando

Volvamos a las 11:20. El teléfono de Jorge sube el cierre, hecho sobre la versión 7 de la orden. Pero en el servidor la orden ya va por la versión 8: la reasignación de Ismael. Hay un **conflicto** (*conflict*): dos cambios hechos sobre la misma versión, sin que ninguno supiera del otro.

El número de versión es lo que permite verlo. Cada vez que el servidor acepta un cambio, la versión de la orden sube en uno, y cada cambio que llega dice sobre qué versión se hizo. Si coinciden, no hay nada que decidir. Si no, alguien cambió la orden mientras tanto. A esta técnica se le dice **control de concurrencia optimista** (*optimistic concurrency control*): no se bloquea nada por si acaso, y se revisa al final.

Detectar el conflicto es la parte fácil. La difícil es **la regla para resolverlo**, y hay que escribirla antes de que pase. Las más comunes:

- **Gana el último que llega al servidor** (*last write wins*). Es la que se obtiene sin pensar, y la peor: el cierre de Jorge pisa la reasignación sin que nadie se entere, y Marta sigue con la orden en su lista.
- **Gana la hora del teléfono.** Parece más justa, pero el cierre de las 10:20 es «más viejo» que la reasignación de las 10:35 y pierde. El trabajo hecho en la casa (la ONT colgada, la potencia medida, la firma de Elena) queda fuera del sistema.
- **Gana el servidor.** Todo lo que llega sobre una versión vieja se rechaza y se aparta para revisar. Es segura para los datos, pero cada conflicto se vuelve trabajo manual.
- **Reglas por tipo de cambio.** La que usan los FSM maduros: **lo que pasó en la calle no se puede deshacer; lo planificado sí**. Un cierre, una llegada o una medición son hechos; una asignación o una cita son planes. Si un hecho choca con un plan, gana el hecho: el servidor guarda el cierre, revierte la reasignación, avisa a Marta y le explica a Ismael qué pasó. Si dos planes chocan, gana el despacho, que es el dueño de la planificación.

En todos los casos, el conflicto y su resolución quedan en la historia de eventos. Leonor, la supervisora, tiene que poder ver mañana que la orden estuvo reasignada quince minutos y por qué volvió.

*Diagrama: **El conflicto de la instalación de Elena.** Cuatro participantes: la app de Jorge sin señal, el servidor, la consola de Ismael y la app de Marta. En «campo» (①), Jorge cierra a las 10:20 y el cierre queda en la cola; el servidor sigue con la versión 7. En «despacho» (② y ③), Ismael reasigna a las 10:35, el servidor pasa a la versión 8 y la orden aparece en la app de Marta. En «choque» (④ y ⑤), a las 11:20 llega el cierre hecho sobre la versión 7; el servidor ve la diferencia y aplica la regla: lo hecho en campo gana, versión 9. En «avisar» (⑥ y ⑦), Marta recibe «esta orden ya no es tuya» e Ismael, el porqué.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html#18-diagrama-3))

La regla buena tiene un límite que conviene ver: si la señal de Jorge vuelve cuando Marta ya llegó a la casa, el viaje se perdió igual. Ninguna regla de sincronización reemplaza a una costumbre del despacho: antes de reasignar la orden de un técnico que no sincroniza, llamarlo. Pruébalo.

> **Laboratorio interactivo: Conflicto de sincronización**
>
> Elige la regla de resolución y mueve la hora en que vuelve la señal de Jorge. Mira qué queda en el servidor, qué ven Jorge y Marta, si se pierden las evidencias, cuándo se entera el OSS y si Marta hace un viaje inútil. Después apaga el número de versión y mira qué reglas siguen funcionando.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html#18-lab-1

## Fotos pesadas: subirlas por partes y reintentar sin duplicar

Una instalación deja entre cinco y diez fotos, de dos a cuatro **megabytes** cada una. Con señal débil, subir una foto de 3 MB de un solo intento es una apuesta: si la conexión se corta en el 90 %, se pierde todo y se empieza de nuevo. Y si el teléfono reintenta sin cuidado, el servidor puede terminar con la misma foto dos veces.

La técnica estándar es la **subida por partes reanudable** (*resumable upload*):

1. El teléfono abre una subida con el identificador de la foto (que puso él al sacarla), el tamaño, la cantidad de partes y su **huella**: un resumen calculado con **SHA-256** (*Secure Hash Algorithm*, algoritmo seguro de resumen), un número que cambia por completo si la foto cambia en un solo punto.
2. Manda las partes, de unos cientos de kilobytes cada una, cada una con su número.
3. Si la señal se corta, al volver pregunta «¿qué partes tienes?» y sigue desde la que falta.
4. Al final, el servidor arma la foto, calcula la huella y la compara con la del teléfono. Si coinciden, la guarda con su identificador; si una parte llegó dos veces, se guardó una sola, por su número.

Hay protocolos públicos que hacen exactamente esto, como **tus**, un protocolo abierto de subidas reanudables sobre HTTP, y los servicios de almacenamiento en la nube ofrecen el suyo. Dos decisiones más son de negocio: **las fotos van al final de la sincronización**, para que el cierre y los datos que destraban al OSS no esperen a los megabytes; y **la app puede bajar la resolución** de las fotos que no necesitan detalle (una foto de la fachada no es una foto del conector), algo que el capítulo 7 discute desde el lado de la evidencia.

*Diagrama: **Una foto de 3,2 MB, por partes.** Arriba, la foto de la roseta con su identificador y su huella SHA-256, cortada en siete partes de 512 kB: las tres primeras llegan, la cuarta se corta. Abajo a la izquierda, los cuatro pasos: abrir la subida, mandar las partes, preguntar qué partes tiene el servidor si se corta, y cerrar verificando la huella. A la derecha, por qué conviene: una parte chica llega más fácil, un corte cuesta una parte y no la foto, una parte repetida no duplica nada y la huella prueba que la foto es la misma que sacó el técnico.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html#18-diagrama-4))

## Probar un FSM: reglas, máquina de estados, rutas y redes que fallan

Un FSM tiene una particularidad incómoda para probar: los errores graves no aparecen con la red buena. Aparecen cuando el cierre llega dos veces, cuando dos cambios se cruzan, cuando la cola se vacía a medias. Por eso se prueba en capas, de muchas pruebas chicas y rápidas a pocas grandes y lentas, una forma que se suele dibujar como una **pirámide de pruebas** (*test pyramid*):

- **Pruebas unitarias** (*unit tests*), cientos, de milisegundos cada una: cada transición permitida y prohibida de la máquina de estados, cada regla de asignación, la garantía el día exacto en que vence (la práctica del capítulo [«Garantías y RMA»](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html)), cada validación del cierre. Se escriben con **pytest**, el marco de pruebas más usado en Python.
- **Pruebas de integración** (*integration tests*): la API con su base real. Que un 409 no deje nada guardado, que el estado, la historia y la bandeja se escriban juntos, que la misma clave de idempotencia cree una sola orden.
- **Simulaciones**: muchos actores a la vez con condiciones hostiles. Tres teléfonos sincronizando contra la API con la red cortándose al azar; un mes de órdenes contra el optimizador de rutas; urgencias que entran a media mañana contra el asignador. La pregunta no es «¿funcionó este caso?» sino «¿en mil corridas al azar, se cumplió siempre la regla?»: ninguna orden perdida, ninguna duplicada, ninguna historia imposible. A eso se le dice probar **propiedades** (*property-based testing*), e inyectar fallas a propósito es la idea de la **ingeniería del caos** (*chaos engineering*).
- **Pruebas de punta a punta** (*end-to-end tests*), pocas: una instalación completa, del pedido al cierre, con el CRM y el OSS simulados.

La regla de oro de las simulaciones es la **semilla fija**: el azar del programa sale de un número inicial, y con el mismo número la corrida es idéntica. Si una corrida de mil encuentra un error en la 731, se puede repetir exactamente la 731 hasta arreglarlo.

*Diagrama: **Las pruebas de un FSM, como una pirámide.** En la base, cientos de pruebas unitarias, de milisegundos: cada regla por separado. Encima, decenas de pruebas de integración: la API con SQLite. Más arriba, simulaciones: tres teléfonos con cortes al azar, rutas de un mes. En la punta, pocas pruebas de punta a punta: una instalación completa. A la derecha, cuántas hay, cuánto tardan y qué atrapan; a la izquierda, la flecha que dice que cuanto más arriba, más lentas, más caras y más parecidas a la calle.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html#18-diagrama-5))

### Práctica (en la terminal): Simula tres teléfonos que sincronizan con la red cortándose

Vas a correr el simulador del código del curso: tres teléfonos (Jorge, Marta y Hugo) que trabajan sin señal y sincronizan contra la API del capítulo anterior, con una red que a veces no deja salir el pedido y a veces pierde la respuesta. Al final, el programa le pregunta a la API si alguna orden se perdió o se duplicó. Necesitas el código de ejemplo instalado como en el [capítulo 17](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html); con `--sin-servidor`, la API corre dentro del mismo programa, con una base temporal, y no hace falta otra terminal.

```
# Windows (PowerShell)
cd fsm-ejemplo
.venv\Scripts\Activate.ps1
python -m cap18.sincronizar --sin-servidor
python -m cap18.sincronizar --sin-servidor --regla sin-orden
python -m cap18.sincronizar --sin-servidor --conflicto
python -m cap18.sincronizar --sin-servidor --cortes 0.5 --perdidas 0.3 --semilla 7

# macOS y Linux
cd fsm-ejemplo
source .venv/bin/activate
python -m cap18.sincronizar --sin-servidor
python -m cap18.sincronizar --sin-servidor --regla sin-orden
python -m cap18.sincronizar --sin-servidor --conflicto
python -m cap18.sincronizar --sin-servidor --cortes 0.5 --perdidas 0.3 --semilla 7
```

1. La primera corrida usa la regla `en-orden`: cada teléfono manda su cola de a un cambio, del más viejo al más nuevo, y se detiene en el primer corte. Lee el informe: cuántos envíos no salieron, cuántas respuestas se perdieron y cuántos reenvíos reconoció el servidor como repetidos.
2. La segunda usa `sin-orden`: cada teléfono manda todo lo pendiente a la vez, en cualquier orden. Busca la línea de los cambios que llegaron fuera de orden.
3. La tercera agrega el conflicto: a las 8:20 el despacho reasigna una orden de Jorge a Marta mientras Jorge trabaja sin señal. Busca el aviso que aparece en el teléfono de Jorge.
4. La cuarta duplica los cortes y las pérdidas y cambia la semilla. Si quieres leer el código, empieza por la clase `Telefono` de `cap18/sincronizar.py`.

**Qué observar:** en las cuatro corridas la verificación final dice lo mismo: 15 órdenes creadas, 15 en el servidor, ninguna duplicada, ninguna sin completar y ningún evento repetido, aunque se perdieron decenas de respuestas y los teléfonos reenviaron. Los reenvíos que el servidor reconoce como repetidos son la idempotencia del capítulo 17 trabajando: la misma clave, la misma respuesta. Con `sin-orden` aparecen cambios que llegan antes que el paso anterior (un «en sitio» antes del «en camino»); la máquina de estados los rechaza con `409` y quedan en la cola hasta el próximo intento, así que tampoco se rompe nada, pero se gastan envíos. Con el conflicto, el teléfono de Jorge recibe «la orden fue reasignada a T02; se descartan 3 cambios hechos sin señal»: este simulador usa la regla «gana el servidor». Compárala con «lo hecho en campo gana» del laboratorio: cambiar esa regla en el código es un buen ejercicio para quien programa. Con más cortes, la mañana cuesta más envíos, pero el resultado no cambia: esa es la propiedad que se prueba.

## Datos de prueba realistas: un barrio, un mes de órdenes y técnicos simulados

Las pruebas son tan buenas como los datos con que se corren. Con diez órdenes inventadas a mano, todo funciona; con un mes real aparecen la orden que se reprogramó tres veces, el técnico que trabaja los sábados, la avería masiva de un domingo y el serial mal tecleado. Pero los datos reales de clientes no se usan para probar: son personales, y copiarlos a un ambiente de pruebas es justamente lo que las leyes de protección de datos piden evitar.

La salida es un **generador de datos sintéticos** (*synthetic data*): un programa que inventa un barrio entero con las mismas formas que el real. El código del curso trae uno, `datos/generar_datos.py`, que con la semilla 2026 genera dos meses de Fibra Ejemplo en Las Acacias, octubre y noviembre de 2026: las 512 casas en su grilla, ocho técnicos propios y de Cuadrillas del Valle con sus turnos y habilidades, más de 600 órdenes con su historia de estados, mediciones, stock de tres camionetas y auditorías. Y siembra a propósito lo que cada capítulo necesita encontrar: la caída de la tarjeta 5 del domingo 1 de noviembre, un técnico que deja conectores sucios, una caja de manzana con humedad, un modelo de ONT que falla más, tres seriales mal tecleados.

Tres reglas hacen útil un generador así:

- **Que respete las reglas del sistema.** El generador del curso usa la misma máquina de estados de `api/maquina.py` para comprobar que cada historia que inventa es posible. Si no, las pruebas encontrarían errores que la calle nunca produce.
- **Que tenga los casos raros con la frecuencia correcta.** No sirve un mes donde todo sale bien, ni uno donde todo sale mal: los clientes ausentes, las reprogramaciones y las fallas tempranas tienen que aparecer en proporciones creíbles.
- **Que sea reproducible.** Con la misma semilla, los mismos archivos, para que dos personas que corren la misma prueba vean lo mismo.

## Poner en marcha: piloto en una zona, migrar las órdenes abiertas y convivir con el sistema anterior

El último riesgo no está en el código: está en el día en que el FSM nuevo empieza a mandar técnicos de verdad. Un error ahí no es una prueba que falla; es una cuadrilla en la puerta equivocada. Por eso la puesta en marcha se hace por partes.

**Primero, un piloto en una zona.** Las Acacias es un buen candidato: un barrio, ocho técnicos, dos empresas, unas treinta órdenes por día y una supervisora, Leonor, que conoce a todos. Durante un par de semanas, el sistema nuevo trabaja en paralelo con el viejo: las órdenes se cargan en los dos y se comparan los resultados. Es caro (cada orden se carga dos veces), pero es la forma de encontrar lo que las pruebas no vieron: un código de cierre que falta, una plantilla de checklist que no se entiende, un técnico cuyo teléfono no tiene espacio.

**Después, el corte.** Un día elegido, las órdenes nuevas del barrio entran solo al sistema nuevo. Se elige un día de poca demanda (un sábado o un domingo, no un lunes) y con un **plan de vuelta atrás** (*rollback*) escrito: qué se hace si a las 10:00 el sistema nuevo no anda.

**Y el problema de las órdenes abiertas.** El día del corte hay órdenes a medio camino en el sistema viejo: agendadas para la semana siguiente, asignadas, suspendidas esperando material. Hay dos caminos:

- **Migrarlas** el día del corte: se copian al sistema nuevo con su estado, su cita, su técnico y su historia, y se cierran en el viejo. Es un día de trabajo intenso, y cada orden migrada se revisa, pero después todo vive en un solo lugar.
- **Dejar que terminen** en el sistema viejo mientras las nuevas entran al nuevo. No hay que migrar nada, pero durante una o dos semanas atención y despacho miran dos sistemas, y una reprogramación hecha en el viejo no llega al nuevo.

La regla que no se negocia en ninguno de los dos caminos: **una orden vive en un solo sistema a la vez**. El curso [Arquitectura de los sistemas de un telco, cap. 19](https://aaramirez.github.io/arquitectura-de-sistemas-telco/19-migrar-sin-dejar-de-operar.html) trata la migración de sistemas en general; aquí, la del FSM, en el que la calle no espera.

*Diagrama: **La puesta en marcha en el tiempo.** Cinco etapas sobre una flecha: preparar, el piloto en Las Acacias con los ocho técnicos durante unas dos semanas, el corte en un día tranquilo, la convivencia mientras las abiertas terminan o se migran y la ampliación a la central Norte y al resto del operador. Debajo, las órdenes del barrio: en el sistema viejo bajan después del corte y en el nuevo suben; durante el piloto, las dos a la vez. Abajo, las tres reglas: una orden en un solo sistema, el corte en un día tranquilo y siempre un plan para volver atrás.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html#18-diagrama-6))

> **Laboratorio interactivo: Piloto en Las Acacias**
>
> Elige el alcance del piloto, cuántos días se cargan las órdenes en los dos sistemas, qué día de la semana se corta y qué se hace con las órdenes abiertas. Mira en el gráfico cuántas órdenes hay en cada sistema día por día, cuántas hay que migrar y cuántos días conviven los dos.
>
> Modelo simplificado: dos tercios de las órdenes son instalaciones agendadas a unos cinco días y un tercio, reparaciones de uno o dos días. Las órdenes por día de la central Norte y del operador son de ejemplo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html#18-lab-2

> **Un caso real.** Un operador FTTH de la región puso en marcha una app de campo nueva para todas sus cuadrillas el mismo lunes, después de probarla durante semanas en la oficina, con buena señal. Esa semana, las órdenes cerradas en edificios con mala cobertura llegaban con horas de atraso o no llegaban, y algunas aparecían dos veces. Despacho, al no verlas cerradas, las reasignaba, y dos técnicos terminaban en la misma casa. La app volvió atrás en tres días. La segunda puesta en marcha fue distinta: una zona piloto, un simulador que cortaba la red al azar en las pruebas, un número de versión en cada orden y una regla escrita para los conflictos. La lección: la red de la calle es parte del sistema, y se prueba como tal.

> **En la práctica.** Si eres técnico, «cambios pendientes» no es un error: es la app haciendo su trabajo; lo que conviene es no desinstalarla ni borrar sus datos con cambios sin subir. Si despachas, mira la hora de la última sincronización antes de reasignar la orden de alguien, y si pasó mucho, llama. Si coordinas una puesta en marcha, pide ver la regla escrita para los conflictos y el plan de vuelta atrás antes de la fecha, no después. Y si programas, prueba con la red cortándose al azar y una semilla fija: es la única forma de encontrar los errores que la calle encuentra el primer día.

Lo que te llevas: **la app guarda primero, sincroniza después y resuelve los conflictos con reglas escritas; el sistema se prueba con la red cayéndose, porque así es la calle.** La versión de cada orden delata los choques, la regla de que lo hecho en campo gana sobre lo planificado los resuelve, las fotos suben por partes sin duplicarse y la puesta en marcha empieza por un barrio, con una orden viviendo en un solo sistema a la vez.

### Pruébate

- **¿Por qué el motor de sincronización sube la cola antes de bajar los cambios del servidor?**
  Respuesta: Para que el servidor decida los conflictos con lo que hizo el técnico ya adentro; lo que se baja después ya trae el resultado de esa decisión.
- **¿Qué permite detectar que un cambio llegó sobre una orden que ya había cambiado?**
  Respuesta: El número de versión: cada cambio dice sobre qué versión se hizo, y si no coincide con la actual del servidor, hubo otro cambio en el medio.
- **Jorge cerró sin señal la orden que Ismael reasignó a Marta. ¿Qué hace la regla «lo hecho en campo gana»?**
  Respuesta: Guarda el cierre, revierte la reasignación, avisa a Marta que la orden ya no es suya y le explica a Ismael qué pasó; todo queda en la historia.
- **¿Por qué «gana la hora del teléfono» no es una buena regla para ese caso?**
  Respuesta: Porque el cierre de las 10:20 es más viejo que la reasignación de las 10:35 y pierde, aunque el trabajo ya esté hecho en la casa: las evidencias quedan fuera del sistema.
- **¿Para qué sirve la huella SHA-256 de una foto que sube por partes?**
  Respuesta: Para que el servidor compruebe, al armarla, que la foto que llegó es exactamente la que sacó el técnico, sin partes faltantes ni cambiadas.
- **¿Por qué un generador de datos de prueba usa una semilla fija?**
  Respuesta: Para que cada corrida produzca exactamente los mismos datos y un error encontrado se pueda repetir hasta arreglarlo.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué son los CRDT y por qué algunas apps colaborativas los usan para combinar cambios sin conflictos?
   Pista: busca «conflict-free replicated data types».
2. ¿Qué diferencia hay entre un reloj de pared y un reloj lógico, y por qué los sistemas distribuidos no confían en la hora de cada equipo?
   Pista: busca «relojes de Lamport».
3. ¿Cuánto espacio y cuánta batería consume en un teléfono una base local con fotos, y qué hacen las apps cuando el teléfono se queda sin espacio?
   Pista: busca «almacenamiento local en apps móviles límites».
4. ¿Qué es el cifrado en reposo y cómo protege los datos de una app si el teléfono se pierde?
   Pista: busca «cifrado de base de datos SQLite en el teléfono».
5. ¿Qué son las pruebas canario y los despliegues azul-verde, y en qué se parecen a un piloto por zona?
   Pista: busca «canary release blue green deployment».

### Para saber más

- [La app del técnico, capítulo 7 de este curso](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html) · lectura
- [Protocolo tus para subidas reanudables (inglés)](https://tus.io/protocols/resumable-upload) · norma
- [SQLite: cuándo usarla (inglés)](https://www.sqlite.org/whentouse.html) · referencia
- [Documentación de pytest (inglés)](https://docs.pytest.org/) · referencia
- [Migrar sin dejar de operar, capítulo 19 de Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/19-migrar-sin-dejar-de-operar.html) · lectura
