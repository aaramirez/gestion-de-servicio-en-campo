---
titulo: "Los tipos de orden de trabajo y los datos que lleva cada una"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
posicion: "Capítulo 02 de 18"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Los tipos de orden de trabajo y los datos que lleva cada una

*Una instalación, una reparación y un retiro se parecen en el mapa, pero no en lo que piden: otra habilidad, otra duración, otros materiales y otro dueño del costo. Este capítulo recorre los tipos de orden de un operador de fibra y los datos que necesita cada uno.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html.

El lunes del capítulo 1, Ismael tenía 31 puntos en el mapa de Las Acacias. Vistos de lejos eran iguales: una dirección y una hora. Vistos de cerca, no se parecían en nada. Una instalación pedía una hora y media, una ONT nueva, doscientos metros de fibra y un técnico que supiera conectorizar. Un retiro pedía veinte minutos, una bolsa y una etiqueta. La avería de las manzanas 7 y 8 no tenía ni casa ni cliente: tenía una caja en la calle y una cuadrilla con fusionadora.

Si el FSM los tratara a todos igual, mandaría al técnico equivocado, reservaría el tiempo equivocado y le cobraría a quien no corresponde. Por eso la primera decisión que toma el sistema con cada pedido es **qué tipo de orden crear**. Este capítulo recorre los tipos de un operador de fibra, qué cambia entre ellos y qué datos necesita cada uno para que la visita salga bien.

## El taller mecánico

> **Imagínalo así.** Piensa en un taller mecánico. No es lo mismo el servicio de los 10.000 km que una grúa a medianoche. El servicio se agenda con días, dura dos horas, usa un filtro y un aceite que se saben de antemano y lo paga el dueño del auto. La grúa no se agenda: sale ya, no se sabe qué va a encontrar y, si el auto está en garantía, la paga la marca. En el mostrador, antes de mover un dedo, el recepcionista escribe en la orden qué tipo de trabajo es, porque de eso depende quién lo hace, cuánto tiempo bloquea en el taller y a quién se le factura.

En un FSM, el **tipo de orden** (*work order type*) cumple el papel de esa línea que escribe el recepcionista. Es una **plantilla** (*template*): cuando el sistema crea una orden de un tipo, ya sabe qué campos tienen que estar llenos, qué **habilidad** (*skill*) debe tener el técnico, cuánto dura en promedio, qué materiales se prevén y quién paga. El despachador no tiene que recordar nada de eso; lo trae el tipo.

En Fibra Ejemplo hay nueve tipos. La figura los pone lado a lado.

*Diagrama: **Los nueve tipos de orden de Fibra Ejemplo.** Una fila por tipo y cuatro columnas: quién pide la orden, qué habilidad exige, cuánto dura en promedio en la casa (la barra azul) y quién paga. Las filas en color son las que pide un cliente; las blancas, las que nacen dentro del operador. Fíjate en la última columna: los cuatro tipos en rosado no los paga el operador. La instalación y el traslado tienen un cargo para el cliente, el cambio de plan con visita también, y la garantía la paga quien hizo mal el trabajo anterior o el fabricante del equipo.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html#02-diagrama-1))

Los números de duración son de ejemplo, pero no al azar: son los promedios que un FSM aprende de las órdenes cerradas y que usa la agenda del capítulo 4 para calcular cuántas visitas caben en un día.

## Instalación: la primera visita

La **instalación** (*installation*) es la visita que convierte una venta en un cliente navegando. Es la orden más larga, la que más materiales lleva y la que más pasos tiene, y por eso es la que más se estudia.

La pide el OSS. Cuando una venta llega como **orden de servicio** (*service order*) de alta y el inventario dice que la casa no tiene fibra, el OSS le pide al FSM una orden de trabajo de instalación (el curso [OSS](https://aaramirez.github.io/oss/temario.html) cuenta ese paso desde su lado). La orden llega con datos que el técnico no tiene que buscar: el plan contratado, la caja NAP de la manzana y el puerto reservado, y la ventana que eligió el cliente.

En la casa, el trabajo sigue siempre el mismo orden: revisar la caja y el puerto, tender la **acometida** (*drop*), que es el último tramo de fibra de la caja a la casa, fijar la **roseta óptica** (*optical outlet*) en la pared, **medir la potencia** que llega, conectar la ONT, escanear su número de serie, esperar a que la red la active y probar el servicio con el cliente. Cada paso deja un dato.

*Diagrama: **La instalación de Elena, paso a paso.** Cuatro participantes: Jorge, su app, la activación del OSS y Elena; el tiempo corre hacia abajo. En la llegada (① y ②), Jorge marca «en sitio» y la app guarda la hora y la ubicación. En el trabajo físico (③ a ⑤), tiende la acometida, fija la roseta y mide −21,3 dBm, por encima del umbral de −24 dBm, así que la app lo deja seguir. En la activación (⑥ a ⑧), escanea el serial `EJMP0001A2B3`, la app lo manda y el OSS autoriza la ONT en la OLT y confirma. En el cierre (⑨ a ⑪), prueba la velocidad por cable, saca las fotos, Elena firma y la orden se cierra. A la derecha, cuánto dura cada fase: el trabajo físico se lleva casi toda la hora y media.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html#02-diagrama-2))

Hay un número en la figura que todo el curso usa: el **umbral de aceptación**. La potencia óptica se mide en **dBm** (decibelios referidos a un milivatio), y una ONT de clase B+ funciona entre −8 y −27 dBm según la norma UIT-T G.984.2. Pero instalar justo en el borde es comprar una falla para el mes siguiente: basta un conector que se ensucia para salirse del rango. Por eso cada operador fija un umbral más exigente para aceptar una instalación. **El de Fibra Ejemplo es −24 dBm medidos en la roseta.** En Las Acacias las casas reciben entre −21,2 y −21,6 dBm, así que una medición de −25 dBm no es mala suerte: es un conector sucio o una fibra doblada que hay que corregir antes de irse. El capítulo 8 vuelve sobre la medición; los cursos [GPON](https://aaramirez.github.io/gpon/temario.html) y [ONT](https://aaramirez.github.io/ont/temario.html) explican de dónde salen esos números.

## Reparación por avería y reparación por garantía

La **reparación** (*repair*) es la visita que vuelve a dejar funcionando un servicio que falló. La pide el sistema de tickets cuando el diagnóstico a distancia dice que hace falta ir: la ONT no ve luz, un conector se rompió, un latiguillo está pisado. La luz roja de Carmen, a los tres meses de su instalación, fue una reparación: el latiguillo había quedado bajo el sillón.

La **reparación por garantía** (*warranty repair*) es exactamente el mismo trabajo, pero con otro dueño del costo. Si la ONT de una casa instalada hace seis días deja de funcionar porque el conector de la roseta quedó mal armado, la falla no es mala suerte del cliente ni desgaste de la red: es un trabajo mal terminado. Esa visita la paga quien instaló, si fue un contratista, o queda registrada contra el técnico propio, si fue de la casa. Y si lo que falló fue el equipo, dentro del plazo que da el fabricante, el costo del equipo se le reclama al fabricante.

*Diagrama: **¿Avería o garantía?** Un árbol de tres preguntas, de arriba abajo. La primera: ¿hubo una instalación o una reparación en esta casa dentro del plazo de garantía? Si no, es una reparación por avería y paga el operador. Si sí, la segunda: ¿la causa es del equipo o del trabajo? Si es del trabajo (un conector, una acometida mal fijada), paga quien hizo la visita anterior. Si es del equipo, la tercera: ¿está dentro del plazo del fabricante? Si sí, el operador cambia la ONT y le reclama al fabricante; si no, paga el operador. Abajo, en gris, lo que nunca es garantía: el daño del cliente, como el latiguillo pisado de Carmen.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html#02-diagrama-3))

Para el técnico en la casa no hay diferencia: va, encuentra la falla y la arregla. La diferencia está en los datos. En Fibra Ejemplo, una falla de la instalación dentro de los 30 días siguientes es garantía. Para saber si una reparación lo es, el FSM necesita tres cosas de la orden anterior: **la fecha**, **quién la hizo** y **qué serial dejó**. Y necesita una cuarta de la orden actual: **el código de causa**, que dice qué tenía la falla. Sin esos datos, el sistema no puede decidir, y por defecto paga el operador. El capítulo 10 diseña los códigos de causa y el capítulo 12 trata las garantías a fondo.

## Traslado, cambio de equipo y cambio de plan con visita

Tres tipos nacen de un cambio comercial que necesita manos.

**El traslado** (*relocation*) es la mudanza del servicio. Un año después de su instalación, Carmen se muda de Las Acacias al barrio Los Pinos, que atiende la central Sur. Para el CRM es un solo pedido; para el OSS, la orden de servicio `OS-88210`, con una reserva nueva en la caja `NAP-PIN-06`, puerto 3. Para el FSM son **dos visitas en dos lugares**: un retiro en la casa 214, donde el técnico desconecta la ONT `EJMP0002D214` y deja registrado que salió de esa casa, y la orden de traslado en Los Pinos, que instala esa misma ONT, porque viaja con Carmen. Las dos órdenes van enlazadas y suelen hacerse el mismo día: cuanto más tiempo pasa entre una y otra, más tiempo pasa Carmen sin servicio.

*Diagrama: **Un traslado son dos visitas.** Arriba, la orden de servicio `OS-88210` del OSS: la mudanza de Carmen de Las Acacias a Los Pinos. Debajo, las dos órdenes de trabajo que crea en el FSM: a la izquierda, el retiro en la casa 214 de Las Acacias (caja `NAP-ACA-14`), donde se desconecta la ONT `EJMP0002D214`; a la derecha, el traslado en Los Pinos (caja `NAP-PIN-06`, puerto 3, central Sur), que instala esa misma ONT. La flecha entre las dos dice «mismo día, después de»: la ONT viaja con Carmen, y el puerto viejo se libera en el inventario recién cuando la ONT aparece en línea en la casa nueva.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html#02-diagrama-4))

**El cambio de equipo** (*equipment swap*) reemplaza un equipo que funciona por otro, por una razón que no es una falla del cliente: un lote antiguo que el fabricante dejó de actualizar, un equipo con un problema de seguridad o un cliente que pide un Wi-Fi mejor. Es corto, una media hora, y siempre mueve dos seriales: el que entra y el que sale.

**El cambio de plan con visita** existe porque la mayoría de los cambios de plan no la necesitan. Cuando Elena pasó de 200 a 500 Mbps (la orden `OS-80455`), nadie fue a su casa: el OSS le pidió a la OLT un perfil nuevo y a RADIUS una política nueva, y en minutos navegaba más rápido. Pero si un cliente con Hogar 200 contrata Hogar 500 + Voz y su ONT no tiene puerto de teléfono, alguien tiene que ir a cambiarla. La orden lleva el plan anterior, el nuevo y el equipo que hay que dejar.

La regla que conviene recordar: **el FSM solo recibe la parte de un cambio comercial que necesita manos**. Si el OSS puede hacerlo a distancia, no debe haber orden de trabajo, porque cada orden innecesaria es una camioneta que no está donde hace falta.

## Mantenimiento preventivo: órdenes sin cliente que llama

El **mantenimiento preventivo** (*preventive maintenance*) son las visitas que nadie pidió por teléfono. Las genera un calendario: revisar cada caja NAP una vez por trimestre, limpiar los conectores del armario `ARM-ACA-01` dos veces al año, verificar que los cierres de empalme no tengan humedad antes de la temporada de lluvias.

Estas órdenes tienen tres diferencias con las demás. **No tienen cliente**: el lugar es un elemento de la red (una caja, un armario, un tramo de cable), y sus datos vienen del inventario de planta. **No tienen ventana de cita**: se pueden mover dentro de la semana para llenar los huecos de la agenda. Y **las hace otra cuadrilla**: la de planta externa, con habilidad de empalme y equipos que un instalador de casas no lleva.

Su valor se ve en lo que evitan. Una caja NAP con la tapa rota que se revisa en marzo es una orden de cuarenta minutos; la misma caja llena de agua en mayo son dieciséis clientes sin servicio, una avería masiva y una noche de trabajo. El mantenimiento preventivo es la orden que compite peor por la agenda, porque nadie llama para pedirla, y por eso los FSM le reservan cupo propio.

## Retiro y recuperación: la orden que el cliente no pidió

El **retiro** (*equipment recovery*) es la visita para recuperar un equipo del operador cuando el servicio termina. En casi todos los operadores de fibra, la ONT se entrega en **comodato** (*loan*): es del operador, el cliente la usa mientras paga y la devuelve al irse.

El retiro tiene una dificultad que ninguna otra orden tiene: **el cliente no la pidió y no gana nada con ella**. Se dio de baja o lo cortaron por falta de pago; abrirle la puerta al técnico no está entre sus prioridades. Por eso los retiros tienen más visitas fallidas que cualquier otro tipo, y por eso muchos operadores ofrecen alternativas: dejar el equipo en una tienda o en un punto de entrega.

Lo que justifica la visita es el valor del equipo y la cuenta del inventario. Cada ONT que no vuelve es un equipo que hay que comprar de nuevo y un serial que el inventario sigue marcando «en casa del cliente». La orden de retiro lleva el serial esperado, y el técnico tiene que escanear el que realmente recupera: no siempre coinciden. Raúl, en Fibra Ejemplo, hace los retiros de Las Acacias, y el capítulo 9 sigue a esos equipos hasta la bodega.

## Visita comercial y de factibilidad: mirar antes de vender

La **visita de factibilidad** (*site survey*) es la que se hace antes de vender, cuando el sistema no alcanza para responder si se puede dar el servicio. En la mayoría de las casas no hace falta: el inventario del OSS sabe si hay una caja con puertos libres cerca y la factibilidad se responde sola, en segundos (el curso [OSS](https://aaramirez.github.io/oss/temario.html) lo explica en su capítulo de factibilidad).

Hace falta ir cuando el mapa no alcanza. Un edificio de seis pisos en el borde del barrio: ¿hay ducto para entrar?, ¿dónde se pone el equipo del edificio?, ¿lo permite la administración? Un local comercial que pide una instalación especial. Una casa a 300 metros de la caja más cercana, más lejos de lo que permite una acometida normal.

Esta orden es corta y no lleva materiales, pero lleva algo que las otras no: un **resultado** que no es «hecho» sino «factible» o «no factible», con fotos y un croquis. Ese resultado vuelve al CRM, que decide si la venta sigue. Algunas empresas la hace un técnico; otras, un vendedor con formación técnica, y en el FSM la diferencia es solo la habilidad que pide la orden.

Ahora que conoces los nueve tipos, elige uno y mira cómo cambia la orden.

> **Laboratorio interactivo: Arma la orden**
>
> Elige un tipo de orden y mira qué campos se vuelven obligatorios, qué habilidad pide, cuánto dura en promedio, qué materiales lleva y quién paga. Marca después si el cliente es una empresa o si la casa ya tiene acometida, y mira qué cambia en la prioridad y en la duración.
>
> Las plantillas son las de `modelo/tipos.py` del código de ejemplo. La duración es el promedio en la casa, sin el traslado.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html#02-lab-1

## Los datos de cada orden

Todas las órdenes, de cualquier tipo, comparten un esqueleto. La diferencia entre tipos está en qué partes del esqueleto son obligatorias.

*Diagrama: **La anatomía de una orden de trabajo.** La orden de instalación de Elena, abierta en seis bloques. Identidad: el número de orden, el tipo y la orden de servicio que la originó. Cliente y lugar: el cliente, la dirección y las coordenadas. Tiempo: la ventana, la prioridad y la duración prevista. Trabajo: la habilidad requerida y los materiales previstos. Red y equipos: el servicio, el plan, el puerto `0/5/3/1` y el serial a instalar. Resultado: lo que se llena al cerrar, con la potencia, el serial instalado, las fotos y el código de cierre. Los bloques de arriba los llena quien pide la orden; el de abajo, el técnico.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html#02-diagrama-5))

Uno por uno:

- **Cliente.** El número de cliente que comparten todos los sistemas, no un nombre escrito a mano. Si el FSM usa el mismo identificador que el CRM y el OSS, cualquier sistema puede unir la visita con el reclamo y con la factura. Las órdenes de mantenimiento preventivo no tienen cliente; tienen un elemento de la red.
- **Dirección y coordenadas.** La dirección sirve a las personas; las **coordenadas** (*coordinates*), latitud y longitud, sirven a las rutas y a la app, que calcula los traslados y comprueba que el técnico marcó «en sitio» cerca de la casa. Una dirección sin coordenadas es una orden que el optimizador del capítulo 6 no puede ubicar.
- **Ventana.** La franja que el cliente eligió o que el sistema asignó. Los retiros y el preventivo pueden tener ventanas anchas o ninguna.
- **Prioridad.** Cuánto puede esperar. La reparación de la Farmacia Las Acacias, un cliente pyme con reparación comprometida en ocho horas, pasa delante de un retiro. La avería masiva pasa delante de todo.
- **Habilidad requerida.** Lo que debe saber hacer el técnico: instalar, reparar, empalmar, retirar. Es el primer filtro del despacho.
- **Materiales previstos.** Lo que la camioneta debería llevar: la ONT, metros de acometida, conectores, la roseta. No es lo que se usará, sino lo que se espera usar, para que el técnico no tenga que volver a la bodega.
- **Servicio y equipos.** El servicio del cliente, el plan, el puerto en la red y los seriales: el que se va a instalar, el que se va a retirar o el que está fallando. Estos datos los da el OSS y el FSM no los inventa.
- **Resultado.** Lo que se llena al cerrar: el serial que de verdad quedó, la potencia medida, las fotos, la firma y los códigos de cierre y de causa. Es la parte que vuelve a los otros sistemas.

> **Un caso real.** Un operador FTTH de la región tenía un solo tipo de orden, «visita técnica», con un campo de texto libre para describir el trabajo. Las instalaciones, las reparaciones y los retiros se agendaban con la misma duración y se asignaban a cualquier técnico disponible. Los técnicos llegaban a reparar sin conectores de repuesto, a instalar sin ONT y a retirar sin saber qué serial buscar. Cuando separó la orden en tipos con campos obligatorios, duraciones propias y materiales previstos, bajaron de inmediato las visitas que terminaban en «falta material», y por primera vez pudo calcular cuánto le costaba una instalación frente a una reparación.

### Modelar los tipos en código

*Esta parte es para quien programa; si no es tu caso, puedes saltar al laboratorio siguiente.*

En Python, un tipo de orden se modela bien con una **clase de datos** (*dataclass*), una forma corta de declarar una estructura con campos y tipos. La orden base tiene los campos comunes, que son las columnas del archivo de órdenes. Cada tipo hereda esos campos y cambia solo sus reglas, marcadas con `ClassVar` para que no sean columnas sino datos de la plantilla: la habilidad, la duración, lo obligatorio al crear y lo obligatorio al cerrar. Así se ve, resumido, en el código de ejemplo del curso:

```
from dataclasses import dataclass
from typing import ClassVar, Optional

@dataclass
class Orden:
    orden: str
    casa: Optional[int] = None
    ventana_inicio: Optional[str] = None
    estado_final: Optional[str] = None
    serial_instalado: Optional[str] = None
    serial_retirado: Optional[str] = None

    # reglas del tipo: iguales para todas las órdenes del mismo tipo
    habilidad: ClassVar[str] = ""
    duracion_min: ClassVar[int] = 0
    obligatorios: ClassVar[tuple] = ("casa", "ventana_inicio")
    al_cerrar: ClassVar[tuple] = ()

    def faltantes(self):
        campos = list(self.obligatorios)
        if self.estado_final == "completada":
            campos += list(self.al_cerrar)
        return [c for c in campos if getattr(self, c) in (None, "")]

@dataclass
class Instalacion(Orden):
    habilidad: ClassVar[str] = "instalacion"
    duracion_min: ClassVar[int] = 90
    al_cerrar: ClassVar[tuple] = ("serial_instalado",)

@dataclass
class Retiro(Orden):
    habilidad: ClassVar[str] = "retiro"
    duracion_min: ClassVar[int] = 20
    al_cerrar: ClassVar[tuple] = ("serial_retirado",)
```

El validador lee un archivo de órdenes, crea el objeto del tipo que corresponde a cada fila y junta los campos que faltan. Fíjate en que una instalación completada sin `serial_instalado` es un error, pero un retiro sin ese campo no lo es. La gracia es que las reglas viven en un solo lugar: si mañana la instalación exige un campo más, se cambia la clase y todas las órdenes se validan igual, vengan del OSS, del CRM o de un archivo.

### Práctica (en la terminal): Valida un archivo de órdenes con dataclasses

Vas a descargar el código de ejemplo del curso, mirar las plantillas de los nueve tipos de orden y correr el validador sobre un archivo de dieciséis órdenes con errores sembrados. Necesitas Python 3.11 o más nuevo. Todo queda en la carpeta `fsm-ejemplo`, dentro de un entorno virtual que puedes borrar al terminar. Los datos de Las Acacias ya vienen generados en `datos/`.

```
# Windows (PowerShell)
curl.exe -L -o fsm-ejemplo.zip https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip
tar -xf fsm-ejemplo.zip
cd fsm-ejemplo
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m cap02.validar --tipos
python -m cap02.validar
python -m cap02.validar datos/ordenes.csv

# macOS y Linux
curl -L -o fsm-ejemplo.zip https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip
unzip fsm-ejemplo.zip
cd fsm-ejemplo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m cap02.validar --tipos
python -m cap02.validar
python -m cap02.validar datos/ordenes.csv
```

1. Con `--tipos`, lee la plantilla de cada tipo: su habilidad, su duración, lo obligatorio siempre, lo obligatorio al cerrar y quién paga. Compárala con la figura del principio del capítulo.
2. Sin argumentos, el validador revisa `cap02/ordenes_para_validar.csv`. Lee el resumen (cuántas órdenes leyó, cuántas aceptó y cuántas rechazó) y la lista de rechazos: cada una dice el número de orden y qué tiene mal.
3. Abre ese archivo en una hoja de cálculo o en un editor de texto, busca `OT-90002` y `OT-90005` y comprueba a mano el campo que falta.
4. Con `datos/ordenes.csv`, valida las órdenes del barrio que trae el generador: deberían pasar todas.
5. Si quieres ver el código, abre `modelo/tipos.py` (las plantillas) y `modelo/validador.py` (las reglas).

**Qué observar:** las órdenes rechazadas no fallan al azar: a cada una le falta justo lo que su tipo exige. Una instalación completada sin `serial_instalado`, una reparación sin `codigo_causa`, un retiro sin `serial_retirado`, un preventivo sin `nap`. El mismo campo vacío es un error en un tipo y no en otro: un retiro no instala nada, así que no necesita `serial_instalado`, y un preventivo no tiene casa. Fíjate también en `OT-90016`: alguien escribió el tipo «mudanza», que no existe; en el catálogo se llama `traslado`. Ese es el valor de la plantilla: las reglas dependen del tipo y viven en un solo lugar.

## Pedido, tipo y consecuencia

Elegir el tipo de orden parece un trámite, pero cada error tiene un costo concreto. Si una reparación por garantía se crea como reparación común, el operador paga una visita que debía pagar el contratista. Si un cambio de plan que se podía hacer a distancia se crea como visita, una camioneta pierde una hora. Si un traslado se crea como instalación suelta, nadie va a buscar la ONT de la casa vieja.

> **Laboratorio interactivo: Clasifica los pedidos**
>
> Llegan doce pedidos de clientes de Las Acacias. Para cada uno, elige qué tipo de orden crea el FSM, o si no hace falta visita. Aprieta «Revisar» y mira qué pasa con los que elegiste mal: quién termina pagando, cuánto tiempo de agenda se pierde y qué técnico habría ido.
>
> Duraciones y dueños del costo de las plantillas de Fibra Ejemplo. «Sin visita» quiere decir que el pedido se resuelve a distancia y no debe crear una orden de trabajo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html#02-lab-2

> **En la práctica.** Si trabajas en atención o en ventas, eres muchas veces quien decide el tipo de orden sin saberlo: la opción que eliges en la pantalla del CRM («falla», «mudanza», «cambio de plan») es la que crea la orden. Elegir «falla» para un cliente que se muda manda a un reparador a una casa que se queda vacía. Si trabajas en finanzas, el tipo de orden es la llave del costo: sin él no hay forma de separar lo que cuesta instalar de lo que cuesta reparar, ni de cobrarle al contratista las garantías. Y si trabajas en campo, una orden que llega con el tipo equivocado se nota en la puerta: falta el material o falta la habilidad. Avisa al despacho antes de improvisar, porque la orden mal tipificada también ensucia los indicadores.

La idea con la que cierra este capítulo es la del recepcionista del taller: **antes de mover un dedo, se escribe qué tipo de trabajo es, porque de eso dependen quién va, cuánto tarda, qué lleva y quién paga.**

### Pruébate

- **¿Qué define un tipo de orden en un FSM?**
  Respuesta: Es una plantilla: dice qué campos son obligatorios, qué habilidad debe tener el técnico, cuánto dura en promedio, qué materiales se prevén y quién paga.
- **¿En qué se diferencian una reparación por avería y una por garantía?**
  Respuesta: El trabajo es el mismo; cambia el dueño del costo. En la de garantía, la falla se debe a una instalación o reparación reciente (o al equipo dentro de su plazo), y paga quien hizo el trabajo anterior o el fabricante.
- **El cambio de plan de Elena de 200 a 500 Mbps, ¿generó una orden de trabajo? ¿Por qué?**
  Respuesta: No. Se hizo a distancia: el OSS cambió el perfil en la OLT y la política en RADIUS. Solo hay orden de trabajo cuando el cambio necesita manos, por ejemplo cambiar una ONT sin puerto de voz.
- **¿Por qué el traslado de Carmen son dos órdenes de trabajo?**
  Respuesta: Porque son dos visitas en dos lugares: un retiro en la casa 214, donde se desconecta la ONT, y el traslado en Los Pinos, donde se instala esa misma ONT. Van enlazadas y el mismo día, para que Carmen pase el menor tiempo posible sin servicio.
- **¿Qué tienen de distinto las órdenes de mantenimiento preventivo?**
  Respuesta: No tienen cliente (el lugar es un elemento de la red), no tienen ventana de cita fija y las hace la cuadrilla de planta externa, con habilidad de empalme.
- **Una instalación en Las Acacias mide −25 dBm en la roseta. ¿Se acepta?**
  Respuesta: No. Está dentro del rango de la ONT B+ (−8 a −27 dBm), pero por debajo del umbral de aceptación de Fibra Ejemplo, −24 dBm. Las casas del barrio reciben entre −21,2 y −21,6 dBm, así que hay un conector sucio o una fibra doblada que corregir.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un contrato de comodato y qué dice la ley de tu país sobre quién responde si el equipo prestado se pierde o se daña?
   Pista: busca «comodato» en el código civil de tu país.
2. ¿Qué es una fusionadora de fibra y por qué un empalme por fusión pierde menos que uno mecánico?
   Pista: busca «empalme por fusión frente a empalme mecánico».
3. ¿Qué es la herencia de clases en programación orientada a objetos y qué problema resuelve?
   Pista: busca «herencia programación orientada a objetos».
4. ¿Qué es un CSV y por qué un archivo abierto y guardado en una hoja de cálculo puede cambiar sus datos sin avisar?
   Pista: busca «CSV ceros a la izquierda Excel».
5. ¿Cómo hacen los operadores de televisión por cable para recuperar los decodificadores cuando un cliente se da de baja?
   Pista: busca «recuperación de equipos en comodato operadores».

### Para saber más

- [Una instalación sin tocar nada, capítulo 40 de Cómo funciona un telco](https://aaramirez.github.io/telco/40-una-instalacion-sin-tocar-nada.html) · lectura
- [La fuerza de trabajo en campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [dataclasses: clases de datos (documentación de Python)](https://docs.python.org/es/3/library/dataclasses.html) · referencia
- [Visitas de mantenimiento en ERPNext (documentación, inglés)](https://docs.erpnext.com/docs/user/manual/en/maintenance-visit) · referencia

Lo que te llevas: **cada tipo de orden es una plantilla: define qué datos pide, qué habilidad exige, cuánto dura y quién paga.**
