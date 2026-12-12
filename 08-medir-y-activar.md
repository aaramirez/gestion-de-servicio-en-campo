---
titulo: "Medir y activar desde campo: potencia, velocidad y la ONT en línea"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 08 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Medir y activar desde campo: potencia, velocidad y la ONT en línea

*«Quedó funcionando» no es un cierre: es una opinión. Este capítulo muestra los números con que el técnico prueba que la instalación quedó bien (la luz que llega, la velocidad que sale) y cómo, desde la misma app, pone la ONT en línea hablando con el gestor de OLT y el ACS sin llamar a nadie.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html.

Jorge terminó de instalar la roseta en la casa 14 de la calle Los Sauces. La acometida está tendida, el conector limpio, la ONT de Elena todavía en su caja. Antes de enchufarla, saca de la mochila un aparato del tamaño de un control remoto, lo conecta a la roseta y mira la pantalla: −21,3 dBm. En la app toca «Medir potencia», escribe el número (o el medidor lo manda solo por Bluetooth) y la app le muestra un círculo verde: pasa.

Después escanea la etiqueta de la ONT, la conecta y toca «Activar». En la central nadie aprieta nada: en un minuto y medio la luz PON queda fija, la app dice «ONT en línea, Wi-Fi configurado», Jorge conecta su computadora por cable y mide 236 Mbps para un plan de 200. Tres números (potencia, serial y velocidad) que quedan guardados con la orden. Son la prueba de que el trabajo quedó bien y la línea de base de cualquier visita futura.

Este capítulo recorre esos números y esa activación: qué se mide, dónde, con qué umbral, cómo se lee el serial sin teclearlo, qué mensajes viajan cuando el técnico toca «Activar» y qué hace cuando algo falla con el cliente mirando.

## La potencia óptica en una línea, y el umbral que fija el operador

La potencia óptica es cuánta luz llega por la fibra hasta la casa. Se mide en **dBm** (decibeles referidos a un milivatio), una escala en la que los números negativos son normales: 0 dBm es un milivatio, −10 dBm es la décima parte, −20 dBm la centésima. Cuanto más negativo, menos luz. Cómo se calcula lo que se pierde en el camino, por qué la fibra, los splitters y los conectores restan lo que restan, y cómo lee la ONT su propia potencia, está a fondo en los cursos [GPON](https://aaramirez.github.io/gpon/06-presupuesto-optico.html) y [ONT](https://aaramirez.github.io/ont/10-diagnostico-optico.html). Aquí se usa el resultado.

> **Imagínalo así.** Piensa en el agua que llega a una casa por una cañería larga. La planta potabilizadora la manda con buena presión, y cada tramo, cada codo y cada llave le quitan un poco. El fontanero no necesita saber hidráulica para aceptar la instalación: abre la canilla con un manómetro y mira si la presión está por encima de la marca que fija la empresa de agua. Si está justa, aunque salga agua, sabe que el primer codo que se tape va a dejar a la familia sin ducha.

La ONT de Fibra Ejemplo es de **clase B+**, y la norma UIT-T G.984.2 fija su rango de trabajo: funciona con cualquier potencia de bajada entre **−8 y −27 dBm**. Por encima de −8 la luz la encandila; por debajo de −27 empieza a perder datos. Pero que funcione no alcanza para aceptar una instalación. Una casa que recibe −26,5 dBm navega hoy y se cae mañana, cuando un conector se ensucie un poco o una acometida se doble en una tormenta.

Por eso cada operador fija su **umbral de aceptación** (*acceptance threshold*), un valor más exigente que el borde de la norma, que deja margen para el envejecimiento de la planta. El de Fibra Ejemplo es este, y todo el curso lo usa:

> **Umbral de aceptación de Fibra Ejemplo: −24 dBm o más, medidos en la roseta.** Además, la medición no puede quedar más de 2 dB por debajo del valor que calculó el diseño para esa casa.

Son 3 dB de margen sobre el borde de −27, la mitad de la luz. La segunda regla, la del diseño, atrapa otra cosa: una casa de Las Acacias debería recibir entre −21,2 dBm (la más cercana, a 3,2 km de la central) y −21,6 dBm (la más lejana, a 4,6 km). Si una casa que debería recibir −21,6 mide −23,9, pasa la primera regla pero no la segunda: faltan 2,3 dB que alguien dejó en un conector sucio, en un empalme mal hecho o en una acometida doblada. Mejor encontrarlos hoy, con el técnico en la casa, que dentro de tres meses en una reparación.

*Diagrama: **Dónde se pierde la luz de la casa más lejana de Las Acacias.** Una escalera que baja de izquierda a derecha, en dBm. Empieza en +3 dBm a la salida de la `OLT-NORTE-1`. El primer escalón es la fibra (4,6 km a 0,25 dB/km: 1,15 dB); el segundo y más grande, los dos splitters 1:8 en cascada (21,0 dB); el tercero, los cuatro conectores (1,6 dB); el cuarto, los ocho empalmes (0,8 dB). Llega a −21,6 dBm en la roseta. Dos líneas horizontales cruzan la figura: el umbral de aceptación de Fibra Ejemplo en −24 dBm y el borde de la ONT clase B+ en −27 dBm. Entre −21,6 y −24 quedan 2,4 dB de holgura para la suciedad y los años; entre −24 y −27, el margen que protege el operador.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html#08-diagrama-1))

Mueve las piezas de una casa y decide tú si la aceptarías.

> **Laboratorio interactivo: ¿Pasa o no pasa?**
>
> Elige una casa de Las Acacias o mueve la distancia de fibra, la cantidad de conectores sucios y de empalmes extra, y si la acometida tiene una curva cerrada. Mira la potencia que llega a la roseta, compárala con el umbral de −24 dBm y con el valor de diseño, y decide si la instalación se acepta. Busca la combinación que pasa la primera regla y falla la segunda.
>
> Valores del curso de GPON: la OLT emite +3 dBm; 0,25 dB/km a 1490 nm; splitters 1:8 de 10,5 dB; 4 conectores de 0,4 dB y 8 empalmes de 0,1 dB. Suciedad de ejemplo: 0,8 dB por conector sucio; curva cerrada: 1,5 dB. Umbral de Fibra Ejemplo: −24 dBm en la roseta y no más de 2 dB bajo el diseño.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html#08-lab-1

## Medir en la roseta y en la ONT

Hay dos lugares donde se puede leer la potencia de la casa, con dos instrumentos distintos, y conviene saber qué dice cada uno.

**En la roseta, con un medidor de potencia.** El **medidor de potencia óptica** (*optical power meter*, OPM) es el aparato de mano de Jorge. Se conecta directamente a la roseta, antes de enchufar la ONT, y lee la luz de bajada en 1490 nm. Es la medición de referencia: es precisa, no depende de la ONT y dice exactamente cuánta luz entregó la planta en la pared del cliente. Es la que se compara con el umbral. Un **medidor PON** (*PON power meter*), un modelo que se intercala entre la roseta y la ONT, permite además medir sin cortar el servicio y ver la luz de subida que manda la ONT, algo útil en las reparaciones. Los detalles de cada medidor están en el [capítulo 11 de «GPON»](https://aaramirez.github.io/gpon/11-medir-la-potencia.html).

**En la ONT, leída desde la OLT.** Una vez en línea, la ONT mide su propia potencia de recepción y se la informa a la OLT, que la publica a su gestor. Cualquiera con acceso al gestor de OLT, al NMS o a la app de campo puede ver «la ONT de Elena recibe −21,6 dBm» sin ir a la casa. Esa lectura es comodísima, pero menos precisa que la del medidor: el sensor de la ONT es más barato y puede diferir en uno o dos dB, y la lectura incluye el latiguillo entre la roseta y la ONT.

*Diagrama: **Dos lecturas de la misma luz.** En la franja del operador, la `OLT-NORTE-1` en la central Norte, el armario de la entrada del barrio y la caja NAP de la manzana, unidos por fibra. En la franja de la casa, la roseta, el latiguillo y la ONT. Dos puntos de medición: ① el medidor de potencia de Jorge enchufado a la roseta, antes de conectar la ONT, que lee −21,3 dBm y es la medición de aceptación; ② la ONT ya en línea, que mide su propia potencia y la informa a la OLT, que la publica al gestor de OLT y de ahí a la app: −21,6 dBm, con el latiguillo incluido y la precisión de un sensor más barato. Abajo, en gris, cuándo se usa cada una: la ① para cerrar la instalación; la ② para vigilar desde la oficina todos los días.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html#08-diagrama-2))

La regla de Fibra Ejemplo es usar las dos, cada una para lo suyo. La medición en la roseta se toma una vez, en la instalación, y es la evidencia del cierre: si la planta entregó luz suficiente, el problema futuro no será de la planta. La lectura de la ONT se toma todos los días desde la oficina y sirve para comparar: si la ONT de Elena bajó de −21,6 a −24,5 en un mes, algo cambió entre la central y su casa, y conviene ir antes de que llame ([capítulo 13](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html)).

La app de campo muestra las dos juntas en la pantalla del paso «Activación»: la que el técnico midió en la roseta y la que la OLT reporta de la ONT recién activada. Si difieren en más de 3 dB, algo está mal entre la roseta y la ONT: casi siempre un latiguillo sucio o doblado. Es más barato descubrirlo ahí que en la próxima reparación.

## La prueba de velocidad: dónde y cómo se mide

La potencia dice que la luz llega. La **prueba de velocidad** (*speed test*) dice que el servicio funciona de punta a punta: que la ONT está activada, que el plan correcto está aplicado y que el cliente recibe lo que contrató. Es la segunda medición obligatoria del cierre.

Una prueba de velocidad descarga y sube datos durante unos segundos contra un **servidor de pruebas** (*test server*) y cuenta cuántos bits pasaron por segundo. El resultado depende de todo lo que hay en el camino, no solo de la fibra: la tarjeta de red de la computadora, el cable, el Wi-Fi, el servidor de pruebas y la red que hay entre la casa y ese servidor. Por eso dónde y cómo se mide cambia el número, a veces a la mitad.

**Por cable, desde la computadora del técnico.** Fibra Ejemplo mide siempre así: la computadora de Jorge conectada a un puerto de red de la ONT con un cable de categoría 5e o superior, contra un servidor de pruebas dentro de la red del operador. El puerto tiene que ser **Gigabit Ethernet** (1.000 Mbps): un puerto o un cable viejo de 100 Mbps corta cualquier plan de 200 o 500 en unos 94 Mbps, y parece una falla del servicio cuando es una falla del cable. Con esa medición se compara contra el plan: Fibra Ejemplo acepta si llega al **90 % del plan** o más, porque los protocolos de la red se llevan unos pocos puntos de cada cien. Un plan de 500 que mide 470 por cable está bien.

**Por Wi-Fi, para mostrarle al cliente.** Después, el técnico puede medir por Wi-Fi para mostrarle al cliente cómo navega en la sala y en el dormitorio. Esa medición se guarda, pero no decide el cierre: dice cómo es el aire de la casa, no cómo quedó la instalación.

### Por qué el plan de 500 Mbps no se prueba con el teléfono del cliente

Imagina que Jorge instala un plan «Hogar 500» y, para terminar rápido, le pide al cliente su teléfono, abre una página de prueba y mide 180 Mbps. El cliente frunce el ceño: pagó 500. ¿Quedó mal la instalación? Casi seguro que no. El teléfono es el eslabón más débil de la cadena:

- **Su Wi-Fi tiene techo.** Un teléfono con Wi-Fi 4 (IEEE 802.11n) no pasa de unos 150 Mbps reales; uno con Wi-Fi 5 (802.11ac) y dos antenas llega a 400 o 500 solo pegado al router y sin vecinos en el mismo canal.
- **La distancia y las paredes restan.** Cada pared y cada metro bajan la velocidad, y en la banda de 2,4 GHz el techo es mucho más bajo que en 5 GHz.
- **El teléfono hace otras cosas.** Las aplicaciones que se sincronizan en segundo plano y el propio procesador del teléfono limitan lo que puede medir.

El resultado es que una prueba con el teléfono del cliente mide el teléfono, no la instalación, y deja una evidencia que dice «la casa recibe 180 de 500». Si esa orden vuelve en una reparación, el que la abra creerá que el problema empezó el día de la instalación. Por eso la regla es firme: **el cierre se prueba por cable; el Wi-Fi se muestra, se explica y se guarda aparte.** La gestión del Wi-Fi de la casa, sus bandas y sus canales es tema del curso [Gestión remota de equipos](https://aaramirez.github.io/gestion-remota-de-equipos/10-wifi-gestionado.html).

*Diagrama: **El mismo plan de 500 Mbps, medido de tres maneras.** Tres barras horizontales con una línea vertical en 450 Mbps, el 90 % del plan. Arriba, por cable desde la computadora del técnico: 478 Mbps, pasa. En el medio, por Wi-Fi de 5 GHz con una computadora en la misma sala: 410 Mbps, se guarda como dato del Wi-Fi. Abajo, con el teléfono del cliente en el dormitorio, por 2,4 GHz: 92 Mbps, mide el teléfono y las paredes, no la instalación. A la derecha de cada barra, qué decide: solo la de arriba cierra la orden.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html#08-diagrama-3))

### Práctica (en el navegador): Mide tu velocidad por cable y por Wi-Fi

Vas a hacer dos pruebas de velocidad en tu casa con la herramienta pública de Cloudflare, sin registrarte, y comparar. Necesitas una computadora que pueda conectarse por cable y por Wi-Fi (si no tienes cable, haz las dos pruebas por Wi-Fi: una al lado del router y otra en el cuarto más lejano).

1. Conecta la computadora al router con un cable y apaga su Wi-Fi. Abre [speed.cloudflare.com](https://speed.cloudflare.com) y espera a que termine. Anota la descarga, la subida y la **latencia** (*latency*), el tiempo de ida y vuelta.
2. Desconecta el cable, enciende el Wi-Fi, quédate al lado del router y repite.
3. Vete al cuarto más lejano de la casa y repite.
4. Si quieres, haz la misma prueba con tu teléfono en ese cuarto.

**Qué observar:** la medición por cable es la más cercana a tu plan; las de Wi-Fi bajan con la distancia y las paredes, y la del teléfono suele ser la más baja. Ninguna es «la velocidad de tu internet»: cada una mide un camino distinto. Si tu plan es de 300 Mbps o más y por cable mides alrededor de 94, mira el cable o el puerto de tu computadora: probablemente sea de 100 Mbps. Los resultados dependen de tu operador, tu plan y tu router.

## Leer el serial: escanear en lugar de teclear

El número de serie de la ONT es la llave que une tres sistemas: el FSM, que lo registra en la orden; el gestor de OLT, que autoriza esa ONT y no otra; y el inventario, que sabe que ese equipo salió de la camioneta de Jorge y ahora está en la casa de Elena ([capítulo 9](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)). Un serial de GPON tiene doce caracteres: cuatro letras del fabricante y ocho dígitos **hexadecimales** (del 0 al 9 y de la A a la F). El de Elena es `EJMP0001A2B3`.

Doce caracteres parecidos, tecleados con el pulgar en una vereda con sol, son una fábrica de errores. El más común es la **transposición** (*transposition*): dos caracteres que cambian de lugar. Es exactamente lo que pasó en la casa 231 de Las Acacias: la ONT instalada era la `EJMP0002E531`, pero la orden se cargó con la `EJMP0002E351`. Un 5 y un 3 cambiados de lugar bastan para que la OLT no encuentre la orden, la ONT quede sin autorizar y el inventario diga que el equipo está en otra parte.

Por eso la app no deja teclear el serial salvo como último recurso. En su lugar, **lo escanea**:

- La etiqueta de la ONT trae el serial impreso y en un **código de barras** (*barcode*) del tipo Code 128, el mismo de las cajas de cualquier producto. Code 128 lleva un **dígito de control** (*check digit*), un carácter calculado a partir de los demás: si el lector lee mal un solo carácter, la cuenta no da y el escaneo se rechaza. Al teclear no hay ninguna verificación así.
- Muchas ONT traen también un **código QR** (*Quick Response code*, código de respuesta rápida), el cuadrado de puntos, con más datos: el serial, la dirección MAC, el nombre y la clave del Wi-Fi de fábrica. Un solo escaneo los carga todos.

La app usa la cámara del teléfono para leer el código. Después hace dos comprobaciones antes de aceptar: que el formato sea válido (cuatro letras del fabricante y ocho hexadecimales) y que ese serial esté en el stock de la camioneta de Jorge. Si no está, la app avisa: puede ser una ONT de otra camioneta, una que ya se instaló en otra casa o una ajena. El escaneo no evita todos los errores (Jorge puede escanear la caja de una ONT y conectar otra), pero elimina el más frecuente, y el emparejamiento del gestor de OLT atrapa el resto.

## Activar desde campo: la app pide, los sistemas hacen

Con la potencia medida y el serial escaneado, Jorge conecta la ONT y toca «Activar». Lo que pasa a continuación lo hacen otros sistemas; el FSM solo pide y espera. Vale la pena seguirlo, porque es donde la app de campo se encuentra con el resto del operador.

*Diagrama: **La activación desde la app, mensaje por mensaje.** Seis participantes: la app de Jorge, el FSM, el gestor de órdenes del OSS (con su orquestador), el gestor de OLT, la `OLT-NORTE-1` y el ACS. ① La app manda «listo para activar» con el serial `EJMP0001A2B3` y la potencia medida. ② El FSM lo pasa al gestor de órdenes como resultado de la tarea de campo. ③ El orquestador le pide al gestor de OLT que autorice esa serie en el puerto `0/5/3`. ④ El gestor la encuentra entre las ONT sin configurar y la autoriza en la OLT; ⑤ la OLT confirma que la ONT está en operación y reporta su potencia. ⑥ El orquestador pide, a la vez, la cuenta al servidor RADIUS (fuera del dibujo) y la configuración al ACS; ⑦ la ONT llama al ACS y recibe su Wi-Fi. ⑧ El orquestador verifica y avisa al FSM, que ⑨ le muestra a Jorge «Servicio listo». A la derecha, las fases: pedir, autorizar, configurar y avisar, con su duración típica.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html#08-diagrama-4))

Paso a paso, en palabras:

1. **La app pide.** Manda al FSM el serial escaneado, la potencia medida y la marca «listo para activar». Si no hay señal en ese momento, el pedido queda en la cola del teléfono ([capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)) y sale apenas vuelva la red.
2. **El FSM entrega el resultado.** Para el OSS, la visita de Jorge es una **tarea de campo** (*field task*) dentro de la orden de servicio de Elena. El FSM le devuelve al gestor de órdenes el resultado de esa tarea: «instalada, con este serial y esta potencia». La orden de servicio y su orquestación son del curso [OSS](https://aaramirez.github.io/oss/07-orquestacion.html).
3. **El orquestador pide autorizar la ONT.** Le dice al **gestor de OLT**, el sistema que habla con todas las OLT del operador: «autoriza la serie `EJMP0001A2B3` en el puerto `0/5/3` de la `OLT-NORTE-1` con el plan de Elena». El gestor busca esa serie entre las ONT sin configurar del puerto, la empareja con la orden y la autoriza. Cómo descubre las ONT nuevas y qué hace cuando algo no coincide está en el [capítulo 08 de «Gestores de OLT»](https://aaramirez.github.io/gestores-de-olt/08-descubrimiento-y-autorizacion.html).
4. **La ONT queda en línea.** La OLT le asigna su número dentro del puerto (la `1`, por eso `0/5/3/1`), le mide la distancia y la deja en operación. El gestor confirma y, de paso, lee la potencia que la ONT informa.
5. **El orquestador pide el resto, a la vez.** A **RADIUS**, el servidor que autoriza la conexión a internet, que cree la cuenta con el plan `PLAN-200`; y al **ACS** (*Auto Configuration Server*, servidor de autoconfiguración), que espere a la ONT. La ONT, apenas tiene conexión de gestión, llama al ACS y recibe su configuración: el nombre y la clave del Wi-Fi que Elena eligió al contratar, la contraseña de administración y los valores del operador. Ese primer contacto, sin que nadie toque el equipo, es el [capítulo 7 de «Gestión remota de equipos»](https://aaramirez.github.io/gestion-remota-de-equipos/07-aprovisionamiento-sin-tocar.html).
6. **Verificar y avisar.** El orquestador comprueba que todo quedó arriba (la ONT en operación, la sesión abierta, el ACS con el equipo configurado) y avisa al FSM, que se lo muestra a Jorge: «Servicio listo». Ahora sí, la prueba de velocidad por cable.

El orden importa: **primero la OLT; después, a la vez, RADIUS y el ACS; al final, la verificación.** Sin la ONT autorizada, el equipo no puede llamar al ACS ni abrir una sesión. Con todo en paralelo, Jorge espera un minuto y medio en lugar de cinco.

Fíjate en quién no aparece: nadie del NOC. En un operador que confía en sus datos, la activación de una instalación normal no necesita a ninguna persona en la oficina. La app pide con datos verificados (un serial escaneado, una potencia en umbral) y los sistemas hacen el resto. Las personas quedan para lo que no coincide.

> **Laboratorio interactivo: Activación desde la app**
>
> Elige si escaneas o tecleas el serial de la ONT de Elena y pide la activación. Sigue el mensaje paso a paso por el FSM, el gestor de órdenes, el gestor de OLT, la OLT y el ACS simulados, y mira qué muestra la app de Jorge en cada momento. Después rompe un paso (la ONT conectada en otro puerto, el gestor de OLT que no responde, la ONT que nunca llega al ACS) y mira qué ve el técnico y a quién le toca escalar.
>
> Simulación con tiempos de ejemplo. La orden de Elena espera la ONT `EJMP0001A2B3` en el puerto `0/5/3` de la `OLT-NORTE-1`; al teclear, el lab escribe una B como un 8, el error más común con el pulgar.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html#08-lab-2

## Cuando la activación falla en la casa

La activación falla pocas veces, pero cuando falla el técnico está en la casa, con el cliente mirando y la siguiente cita esperando. Lo peor que puede hacer la app es mostrar «Error» y nada más: Jorge reinicia la ONT, espera, la reinicia otra vez, llama a la oficina, y la oficina le pregunta el serial. Lo que funciona es que la app le diga **qué paso falló**, **qué puede hacer él** y **a quién le toca si él no puede**.

*Diagrama: **Qué ve el técnico cuando la activación falla.** Una tabla de cinco filas, una por falla, y tres columnas: lo que ve en la app, lo que puede hacer él en la casa y a quién escala. Serial que no coincide: «la OLT ve otra serie»; escanear de nuevo; si sigue, la oficina de altas. ONT en otro puerto: «apareció en 0/5/4, se esperaba en 0/5/3»; revisar la caja NAP; si el error es del inventario, la oficina de altas. ONT que no aparece: «la OLT no ve la ONT»; medir potencia y revisar el latiguillo; si no hay luz, planta. Gestor de OLT sin respuesta: «activación en espera, reintentando»; esperar unos minutos; si pasa de diez, soporte remoto. ONT sin configurar en el ACS: «ONT en línea, Wi-Fi pendiente»; probar navegación por cable; soporte remoto. En verde, la columna del medio: lo que se resuelve sin salir de la casa.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html#08-diagrama-5))

Las fallas más comunes, en el orden en que aparecen en el camino:

- **El serial no coincide.** La OLT ve una ONT nueva en el puerto, pero con otra serie que la de la orden. El gestor de OLT no adivina: muestra la diferencia y espera a una persona. La app de Jorge dice «La OLT ve `EJMP0001A2B3`; la orden dice otra cosa. ¿Escanear de nuevo?». Si Jorge tecleó a mano, casi siempre es eso. Si el serial escaneado es correcto y la orden está mal cargada, la corrige la oficina de altas.
- **La ONT apareció en otro puerto.** La OLT la ve, pero en `0/5/4` y no en `0/5/3`: la acometida quedó conectada en otra caja o en otro puerto de la caja. No conviene autorizarla donde apareció, porque el inventario de planta quedaría mal y la próxima avería se buscaría en otro lugar. Jorge revisa la caja; si el que está mal es el inventario, escala.
- **La ONT no aparece.** La OLT no ve nada nuevo en el puerto. La ONT no tiene luz suficiente o no se presentó. Primero, medir: si la roseta tenía −21,3 dBm, el problema está en el latiguillo o en la ONT; si la luz de la ONT está roja, hay que volver a la roseta y a la caja.
- **Un sistema no responde.** El gestor de OLT, el ACS o RADIUS tardan o no contestan. Aquí la app tiene que ser honesta y no culpar al técnico: «Activación en espera, reintentando». El orquestador reintenta solo; si pasan diez minutos, la app ofrece el botón de soporte remoto con todo cargado.
- **La ONT quedó en línea, pero el ACS no la configuró.** La luz PON está fija y hay internet por cable, pero el Wi-Fi tiene el nombre de fábrica. La activación quedó a medias. Jorge puede cerrar la orden, porque el servicio funciona, pero queda una tarea pendiente para el ACS y el cliente tiene que saber que su Wi-Fi cambiará de nombre en unos minutos.

El patrón es el mismo en todos los casos: **el técnico resuelve lo físico, la oficina resuelve lo administrativo, y la app separa uno de otro.** Un operador que no hace esa separación termina con técnicos reiniciando equipos que no tienen nada y con la oficina pidiendo seriales por teléfono.

> **Un caso real.** Un operador FTTH de la región activaba las ONT desde el NOC: el técnico llamaba, dictaba el serial y esperaba en la línea a que alguien lo cargara en la OLT. En las mañanas de muchas instalaciones, la espera en el teléfono llegaba a veinte minutos por casa, y un error al dictar o al teclear terminaba en otra llamada. El cambio fue hacer que la app pidiera la activación con el serial escaneado y que el gestor de OLT autorizara solo cuando todo coincidía, dejando al NOC la bandeja de lo que no coincidía. La espera bajó a un par de minutos, las llamadas al NOC por altas casi desaparecieron, y los errores de serial pasaron de ser hallazgos de inventario semanas después a ser un aviso en la pantalla del técnico, con la ONT en la mano. La lección: la activación se automatiza desde el dato verificado en el lugar, no desde una llamada.

## Mediciones como dato: la línea de base de la próxima visita

Cada medición que toma el técnico se guarda con la orden, y no como un número suelto. Un registro de medición útil dice:

- **Qué se midió y dónde**: potencia de bajada en la roseta, potencia informada por la ONT, velocidad de bajada y de subida.
- **Con qué**: el medidor de potencia con su número de serie y su fecha de calibración, o la computadora del técnico por cable, o el Wi-Fi de 5 GHz.
- **Cuándo y quién**: la hora del momento y el técnico.
- **Contra qué umbral se juzgó**: −24 dBm y 2 dB del diseño; 90 % del plan. Si el umbral cambia el año que viene, la medición vieja se sigue entendiendo.

Con eso, la medición deja de ser una casilla del cierre y se vuelve una **línea de base** (*baseline*): el valor contra el que se compara la próxima visita. Mira la diferencia en la casa de Carmen Díaz. Cuando la instalaron, la roseta midió −21,4 dBm. Tres meses después llamó con la luz roja de la ONT encendida. Raúl, el técnico de reparaciones, abrió la orden en la app, vio la potencia de la instalación, midió otra vez en la roseta y leyó −21,4: la planta estaba igual que el primer día. El problema tenía que estar entre la roseta y la ONT, y lo encontró en dos minutos: un latiguillo pisado bajo el sillón. Sin la línea de base, habría empezado por la caja de la manzana.

Las mediciones guardadas también sirven sin visita. Si cada día se compara la potencia que informa cada ONT con la que se midió al instalarla, una caída de 3 dB en todas las casas de una caja dice que algo se degradó en la calle antes de que llame nadie. Y si se juntan las mediciones de cierre de un mes, aparece qué técnico o qué contratista deja más casas justas en el umbral, que es materia del [capítulo 11](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html) y del [capítulo 14](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html).

### Práctica (en la terminal): Marca las instalaciones fuera de umbral

Vas a usar el código de ejemplo del curso, `fsm-ejemplo`, para revisar las mediciones de cierre de octubre y noviembre de Fibra Ejemplo en Las Acacias y marcar las que no cumplen, con su motivo. Necesitas Python 3.11 o más nuevo. Descarga el código de [fsm-ejemplo.zip](https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip), descomprímelo y abre una terminal en la carpeta `fsm-ejemplo`. Si ya preparaste el entorno en un capítulo anterior, empieza por el paso que lo activa.

```
# Windows
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap08.mediciones
python -m cap08.mediciones --umbral -25

# macOS y Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap08.mediciones
python -m cap08.mediciones --umbral -25
```

1. Abre `datos/mediciones.csv` y mira sus columnas: la orden, la potencia en dBm, la velocidad en Mbps, el medio de la prueba (`cable` o `wifi`) y el plan de la casa.
2. Lee `cap08/mediciones.py`: aplica las reglas del capítulo, potencia de −24 dBm o más (y no por encima de −8) y velocidad del 90 % del plan o más, y anota el motivo de cada falla.
3. Mira la tabla que imprime: cada instalación fuera de umbral con su técnico y su motivo, un resumen y una tabla por técnico.
4. Córrelo otra vez con `--umbral -25` y mira cuántas fallas por potencia desaparecen.

**Qué observar:** solo unas pocas instalaciones fallan por potencia; muchas más pasan por potencia pero fallan la velocidad, y todas esas tienen la prueba medida por `wifi`. Ninguna falla la velocidad medida por cable. La planta entregó luz suficiente; lo que falló fue la forma de medir, y son las órdenes que una auditoría devolvería por mala evidencia, no por mal trabajo. Mira también la tabla por técnico: dos de ellos miden casi siempre por Wi-Fi, y uno concentra además todas las fallas de potencia. Esa pista se sigue en el [capítulo 14](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html).

> **En la práctica.** Si trabajas en atención o en supervisión, la potencia y la velocidad del cierre son las primeras preguntas para cualquier reclamo de una casa recién instalada. Una instalación con −21,3 dBm en la roseta y 236 Mbps por cable para un plan de 200 quedó bien; si el cliente dice que «anda lento», lo más probable es su Wi-Fi o su equipo. Una instalación cerrada con −23,8 dBm y una prueba por Wi-Fi de 120 Mbps quedó justa y mal medida: vale la pena una visita de control antes de que el cliente vuelva a llamar.

Jorge se va de la casa de Elena con la orden cerrada y tres números guardados: −21,3 dBm en la roseta, `EJMP0001A2B3` en la OLT y 236 Mbps por cable. Si dentro de un año alguien vuelve a esa casa, empieza por ahí. La idea del capítulo es esta: **una instalación se cierra con números, no con «quedó funcionando»; la medición es la evidencia y la línea de base de la próxima visita.**

### Pruébate

- **Una casa de Las Acacias mide −25,0 dBm en la roseta. ¿Funciona la ONT? ¿Se acepta la instalación?**
  Respuesta: Funciona, porque la ONT clase B+ trabaja hasta −27 dBm. Pero no se acepta: el umbral de Fibra Ejemplo es −24 dBm, para dejar margen a la suciedad y al envejecimiento.
- **La casa más lejana del barrio mide −23,9 dBm. Pasa el umbral de −24. ¿Se acepta?**
  Respuesta: No. El diseño dice que debería recibir −21,6 dBm, y la medición queda 2,3 dB por debajo, más de los 2 dB permitidos. Hay pérdida de más en algún conector, empalme o curva, y conviene encontrarla en la visita.
- **¿Por qué la medición de aceptación se hace en la roseta con un medidor y no con la lectura que da la ONT?**
  Respuesta: Porque el medidor es más preciso y mide exactamente lo que entregó la planta en la pared. La ONT usa un sensor más barato, puede diferir en uno o dos dB y su lectura incluye el latiguillo.
- **Un plan de 500 Mbps mide 180 Mbps con el teléfono del cliente en el dormitorio. ¿Quedó mal la instalación?**
  Respuesta: No se puede saber. Esa prueba mide el Wi-Fi del teléfono, la distancia y las paredes. El cierre se prueba por cable, desde la computadora del técnico, contra el 90 % del plan.
- **¿Qué error evita escanear el serial en lugar de teclearlo?**
  Respuesta: Sobre todo las transposiciones, como `EJMP0002E531` cargado como `EJMP0002E351` en la casa 231. El código de barras lleva un dígito de control que rechaza las lecturas equivocadas.
- **¿En qué orden se activa el servicio y por qué?**
  Respuesta: Primero la OLT autoriza la ONT, porque sin eso el equipo no puede hablar con nadie; después, a la vez, RADIUS crea la cuenta y el ACS configura el Wi-Fi; al final se verifica todo y se avisa al técnico.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué son la macrocurvatura y la microcurvatura de una fibra, y por qué una curva cerrada en la acometida resta más luz a 1550 nm que a 1310 nm?
   Pista: busca «pérdidas por curvatura fibra óptica G.657».
2. ¿Cómo se calibra un medidor de potencia óptica y cada cuánto conviene hacerlo?
   Pista: busca «calibración medidor de potencia óptica IEC 61315».
3. ¿Cómo calcula una prueba de velocidad la latencia y la «fluctuación» (*jitter*), y por qué importan para una videollamada más que la velocidad?
   Pista: busca «latencia jitter videollamada».
4. ¿Cómo se calcula el dígito de control de un código de barras Code 128?
   Pista: busca «Code 128 checksum módulo 103».
5. ¿Qué diferencia hay entre los cables de red de categoría 5, 5e y 6, y por qué un cable viejo puede limitar una conexión a 100 Mbps?
   Pista: busca «categorías de cable Ethernet Fast Ethernet Gigabit pares».

### Para saber más

- [UIT-T G.984.2: GPON, capa dependiente de los medios físicos (inglés)](https://www.itu.int/rec/T-REC-G.984.2) · norma
- [Medir la potencia, capítulo 11 de «GPON»](https://aaramirez.github.io/gpon/11-medir-la-potencia.html) · lectura
- [Autodescubrimiento y autorización de ONT, capítulo 08 de «Gestores de OLT»](https://aaramirez.github.io/gestores-de-olt/08-descubrimiento-y-autorizacion.html) · lectura
- [Aprovisionamiento sin tocar, capítulo 7 de «Gestión remota de equipos»](https://aaramirez.github.io/gestion-remota-de-equipos/07-aprovisionamiento-sin-tocar.html) · lectura
- [Prueba de velocidad de Cloudflare](https://speed.cloudflare.com) · herramienta
