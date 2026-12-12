# Gestión de servicio en campo: órdenes, técnicos y calidad

> Cómo funciona y cómo se construye un sistema de gestión de servicio en campo (FSM): los tipos de orden de trabajo y su ciclo de vida, la agenda y la capacidad, el despacho y las rutas, la app del técnico sin conexión, el inventario de la camioneta, el cierre y la auditoría de calidad, las garantías, las reincidencias, los indicadores y las integraciones con CRM, OSS, NMS y ERP, con laboratorios en la página y prácticas en Python.

Autor: Alexander A. Ramírez M.. Licencia: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es). Sitio: https://aaramirez.github.io/gestion-de-servicio-en-campo/

---

# Tabla de contenido

*Los 18 capítulos con sus secciones y sus laboratorios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/temario.html.

## Parte 1 · El mapa

Qué hace un FSM, dónde termina su trabajo y qué es una orden de trabajo, de qué tipos hay y por qué estados pasa.

### 01. Del caso a la casa del cliente: qué es un sistema de servicio en campo

El sistema que decide quién va, cuándo, con qué y cómo se cierra cada visita, y su frontera con el CRM, el OSS, el NMS y el ERP.

- La analogía de la torre de control: el aeropuerto no fabrica aviones ni vende pasajes, pero decide quién despega, cuándo y por qué pista
- Lo que hace un FSM: órdenes de trabajo, agenda, despacho, rutas, app del técnico, materiales en campo, cierre y calidad
- Lo que no hace: el caso del cliente (CRM), la orden de servicio y el inventario de red (OSS), el ticket técnico y las alarmas (NMS), la contabilidad y las compras (ERP)
- La fuerza de campo vista desde el OSS en una línea (en «OSS», cap. «Fuerza de campo»): aquí se abre esa caja
- Las personas: cliente, agente, despachador, técnico, supervisor, contratista y auditor de calidad
- Plataformas del mercado, como ejemplos públicos: Salesforce Field Service, ServiceNow, Dynamics 365, Oracle Field Service; abiertas: Odoo y ERPNext
- Un día de Fibra Ejemplo en Las Acacias: veinte instalaciones, ocho reparaciones, dos retiros y una avería en la central Norte

**Laboratorios**

- ¿Quién lo hace?: arrastra quince tareas (abrir el caso, reservar el puerto, agendar la cita, asignar al técnico, activar la ONT, avisar «va en camino», descontar la ONT del stock…) al sistema que le toca y mira cuáles son del FSM
- Un día en el mapa: mira las órdenes del día de Las Acacias aparecer, asignarse y cerrarse en el mapa, y detén el reloj para ver en qué estado está cada una

**Lo que te llevas:** El FSM es dueño de la visita: quién, cuándo, con qué y cómo quedó; lo que pasa antes y después lo pide o lo entrega a otro sistema.

### 02. Los tipos de orden de trabajo y los datos que lleva cada una

Instalación, reparación, garantía, traslado, cambio de equipo o de plan, mantenimiento preventivo, retiro y visita comercial: qué cambia entre ellas y qué datos necesita cada una.

- La analogía del taller mecánico: no es lo mismo un servicio de los 10 000 km que una grúa a medianoche
- Instalación: la primera visita, la que más pasos y materiales tiene
- Reparación por avería y reparación por garantía: el mismo trabajo, otro dueño del costo
- Traslado, cambio de equipo y cambio de plan con visita: cuando el cambio comercial necesita manos
- Mantenimiento preventivo de la planta externa: órdenes sin cliente que llama
- Retiro y recuperación de equipos: la orden que el cliente no pidió
- Visita comercial y de factibilidad: mirar antes de vender (la factibilidad desde el inventario está en «OSS»)
- Los datos de cada orden: cliente, dirección y coordenadas, ventana, prioridad, habilidad requerida, materiales previstos, servicio y equipos

**Laboratorios**

- Arma la orden: elige un tipo de orden y mira qué campos se vuelven obligatorios, qué habilidad pide, cuánto dura en promedio y qué materiales lleva
- Clasifica los pedidos: llegan doce pedidos de clientes de Las Acacias; decide qué tipo de orden crea cada uno y mira qué pasa si eliges mal

**Prácticas**

- Con Python y `dataclasses`, modela los tipos de orden de Fibra Ejemplo con sus campos obligatorios y valida un archivo de órdenes de ejemplo. Qué observar: qué órdenes rechaza el validador y qué campo les falta

**Lo que te llevas:** Cada tipo de orden es una plantilla: define qué datos pide, qué habilidad exige, cuánto dura y quién paga.

### 03. Estados y ciclo de vida: de creada a cerrada (o a fallida)

Creada, agendada, asignada, en camino, en sitio, completada, fallida o cancelada: qué significa cada estado, quién lo mueve y qué se dispara en cada cambio.

- La analogía del pedido de comida a domicilio: recibido, preparando, en camino, entregado
- Los estados de una orden y quién mueve cada uno: el sistema, el despachador o el técnico
- Transiciones prohibidas: no se cierra una orden que nadie empezó
- Suspendida y pendiente: esperando al cliente, al material o a otra área
- Fallida no es cancelada: por qué el motivo importa tanto como el estado
- Lo que dispara cada cambio de estado: un aviso al cliente, un descuento de stock, una alerta de SLA
- Una orden, muchas visitas: cuando el trabajo necesita volver

**Laboratorios**

- Máquina de estados: mueve una orden de instalación por sus estados con botones, intenta saltos prohibidos y mira qué avisos y descuentos dispara cada transición
- La línea de tiempo de la orden: reproduce la historia real de una orden con dos reprogramaciones y una visita fallida, y mide cuánto tiempo pasó en cada estado

**Lo que te llevas:** El estado de la orden es un contrato entre sistemas: cada transición tiene un dueño, una regla y un efecto.

## Parte 2 · Agendar y despachar

Prometerle al cliente una hora que se pueda cumplir, elegir a la persona correcta para cada orden y ordenar el día de cada técnico.

### 04. Agenda y capacidad: ventanas, cupos y citas que se cumplen

Cuántas visitas caben por zona, por habilidad y por franja, cómo el cliente elige su cita y qué pasa cuando no está en casa.

- La analogía del consultorio médico: los turnos se ofrecen según cuántos médicos hay y cuánto dura cada consulta
- Ventanas de cita: de la mañana entera a dos horas, y lo que cuesta cada promesa
- Capacidad por zona, por habilidad y por día: horas disponibles menos traslados, almuerzo y urgencias
- Cupos y reservas para urgencias y para clientes empresa
- Autoagendamiento: el cliente elige su cita en la web o por WhatsApp (el canal es del CRM)
- Reprogramaciones, confirmación el día antes y citas fallidas
- «Cliente ausente»: cómo se prueba, qué se cobra y cómo se reagenda
- Pronosticar la demanda de órdenes para planificar técnicos (los métodos a fondo están en «Series de tiempo»; la planificación de personal de un call center, en «Cómo funciona un call center»)

**Laboratorios**

- Llena la agenda: mueve el número de técnicos, la duración de cada tipo de orden y el ancho de la ventana, y mira cuántos cupos se ofrecen por franja en Las Acacias y cuántas citas se incumplen
- Autoagendamiento: pide una cita como cliente, cambia de habilidad requerida o de zona, y mira por qué desaparecen algunas franjas
- Cliente ausente: simula una semana con distintas tasas de ausencia, con y sin confirmación previa, y mira las visitas perdidas y su costo

**Prácticas**

- Con Python, calcula los cupos de una semana a partir del turno de cada técnico, sus habilidades y la duración media de cada tipo de orden. Qué observar: qué zona y qué habilidad se quedan sin cupos primero

**Lo que te llevas:** Una cita es una promesa: se ofrece solo la capacidad que existe, y se guarda un margen para lo que no se puede agendar.

### 05. Asignación y despacho: la persona correcta para cada orden

Asignar por habilidad, zona, carga y prioridad, entre cuadrillas propias y contratistas, y rehacer el plan cuando entra una urgencia.

- La analogía del jefe de cocina: cada plato al cocinero que sabe hacerlo y que tiene el fogón libre
- Reglas de asignación: habilidad, zona, carga del día, prioridad y continuidad con el mismo cliente
- Cuadrillas propias y contratistas: cupos, tarifas, zonas y lo que el contratista ve del sistema
- Asignación manual, asistida y automática: qué decide la máquina y qué decide el despachador
- Despacho dinámico: la avería urgente que entra a las once, el técnico que se retrasa y la orden que se cae
- La consola del despachador: mapa, tablero de Gantt y alertas de atraso
- Equidad y carga: que el mejor técnico no termine con todo lo difícil

**Laboratorios**

- Despachador: asigna las órdenes del día de Las Acacias a seis técnicos y dos contratistas con distintas habilidades, y mira citas cumplidas, horas extra y kilómetros
- Entra una urgencia: a media mañana llega una reparación de cliente empresa; elige a quién mover y mira qué citas se caen en cadena

**Prácticas**

- Escribe en Python un asignador por reglas (habilidad, zona y carga) y compáralo con la asignación manual de un día de ejemplo. Qué observar: qué órdenes quedan sin asignar y por qué regla

**Lo que te llevas:** Primero se filtra quién puede (habilidad y zona), después se elige quién conviene (carga, distancia y prioridad), y el plan se rehace cuando el día cambia.

### 06. Optimizar rutas: el problema de ruteo de vehículos en la calle

En qué orden visitar las casas para cumplir las ventanas y manejar menos, por qué es un problema difícil y cómo lo resuelven los programas.

- La analogía del cartero: el mismo reparto, distinto orden, una hora menos de calle
- Del viajante al ruteo de vehículos con ventanas de tiempo (la teoría y los métodos a fondo están en «Investigación de operaciones»)
- Por qué no se prueban todas las combinaciones: cuántas rutas posibles tiene un día de doce visitas
- Heurísticas que funcionan: el más cercano primero, inserción y búsqueda local
- Distancias reales: matriz de tiempos con calles y tráfico, no líneas rectas
- Restricciones de la vida real: almuerzo, regreso a bodega por material, habilidades y cliente que solo puede de tarde
- Rehacer la ruta durante el día y calcular la hora estimada de llegada

**Laboratorios**

- Ordena el reparto: arrastra las visitas de un técnico en el mapa de Las Acacias y compara tu ruta con la del vecino más cercano y con la optimizada
- Ventanas que aprietan: angosta las ventanas de cita de dos a una hora y mira cuántos técnicos más hacen falta para cumplirlas

**Prácticas**

- Con OR-Tools, resuelve el ruteo de cuatro técnicos y treinta visitas con ventanas de tiempo y duraciones por tipo de orden. Qué observar: cuánto cambian los kilómetros y las citas incumplidas al dar más tiempo de búsqueda al solver

**Lo que te llevas:** Las rutas se optimizan con restricciones reales y se recalculan durante el día; la mejor ruta es la que cumple las citas, no la más corta.

## Parte 3 · En la casa del cliente

Lo que pasa cuando el técnico llega: la app que lo guía sin señal, las mediciones que prueban el trabajo y los equipos y materiales que lleva y que deja.

### 07. La app del técnico: trabajar sin señal y no perder nada

La orden en el teléfono: llegada con geolocalización, checklist, fotos, firma del cliente y una sincronización que aguanta el sótano sin cobertura.

- La analogía de la libreta del inspector: anota todo en el lugar y la entrega al volver a la oficina
- El día en el teléfono: lista de órdenes, ruta, datos del cliente y del servicio
- Llegada y salida con geolocalización: lo que prueba y lo que no, y la privacidad del técnico (en «Protección de datos»)
- Checklist guiado por tipo de orden: pasos obligatorios y pasos que dependen de la respuesta anterior
- Fotos y evidencias: qué se fotografía, con qué metadatos y cuánto pesa
- Firma del cliente y conformidad
- Sin conexión: todo se guarda en el teléfono y se sincroniza al volver la señal
- Botones de ayuda: llamar al despacho, pedir soporte remoto, escalar

**Laboratorios**

- Cierra sin señal: completa una instalación en la app simulada con la conexión apagada, vuelve a encenderla y mira qué se sincroniza y en qué orden
- Checklist que se adapta: responde el checklist de una reparación y mira cómo cambian los pasos según lo que encuentras en la casa

**Lo que te llevas:** La app trabaja primero en el teléfono y después en el servidor: el técnico nunca espera a la señal para seguir trabajando.

### 08. Medir y activar desde campo: potencia, velocidad y la ONT en línea

Las mediciones que prueban que el trabajo quedó bien y cómo el técnico activa el servicio desde la app hablando con el gestor de OLT y el ACS.

- La potencia óptica en una línea (a fondo en «GPON» y «ONT»): el rango de la ONT y el umbral de aceptación que fija el operador
- Medir en la roseta y en la ONT: el medidor de potencia y la lectura que da la OLT
- La prueba de velocidad: dónde se mide, por cable o por Wi-Fi, y por qué el plan de 500 Mbps no se prueba con el teléfono del cliente
- Leer el serial: código de barras o QR en lugar de teclear EJMP0001A2B3
- Activar desde campo: la app pide al gestor de OLT que autorice la ONT (en «Gestores de OLT») y al ACS que configure el Wi-Fi (en «Gestión remota de equipos (ACS)»)
- Cuando la activación falla en la casa: qué ve el técnico y a quién escala
- Mediciones como dato: guardarlas con la orden para comparar en la próxima visita

**Laboratorios**

- ¿Pasa o no pasa?: mueve la distancia, los conectores sucios y los empalmes de una casa de Las Acacias, mira la potencia que llega y decide si la instalación se acepta
- Activación desde la app: escanea el serial de la ONT, pide la activación y sigue el mensaje por el FSM, el gestor de OLT y el ACS simulados; rompe un paso y mira qué ve el técnico

**Prácticas**

- Con Python, recibe un archivo de mediciones de cierre (potencia y velocidad) y marca las instalaciones fuera de umbral con su motivo. Qué observar: cuántas pasan por potencia pero fallan por velocidad medida por Wi-Fi

**Lo que te llevas:** Una instalación se cierra con números, no con «quedó funcionando»: la medición es la evidencia y la línea base de la próxima visita.

### 09. El inventario en campo: la camioneta, los seriales y lo que vuelve

El stock de cada técnico, los equipos con serial, el consumo de materiales y la devolución de equipos recuperados, hasta donde empieza la contabilidad del ERP.

- La analogía del maletín del médico a domicilio: sabe qué lleva, qué usó y qué tiene que reponer
- La camioneta como bodega: stock por técnico y por contratista
- Equipos con serial (ONT, routers, decodificadores) y materiales a granel (cable, conectores, grapas)
- Consumo en la orden: el serial instalado, el retirado y los metros de cable
- Retiro y recuperación: el equipo que vuelve, en qué estado y a dónde va
- Reponer la camioneta: pedidos, mínimos y conteos
- Lo que no es del FSM: el costeo, las compras y el asiento contable están en «ERP»; el inventario de red, en «OSS»
- Diferencias y pérdidas: el serial que nadie sabe dónde está

**Laboratorios**

- La camioneta de un técnico: cierra cinco órdenes con consumos y retiros y mira cómo cambia su stock; olvida registrar un serial y mira dónde aparece la diferencia
- Recuperación de equipos: sigue cien ONT retiradas de bajas de Las Acacias y mira cuántas vuelven, cuántas sirven y cuánto vale lo que se pierde

**Prácticas**

- Con `pandas`, concilia el stock teórico de tres camionetas (cargas menos consumos más retiros) con un conteo físico de ejemplo. Qué observar: qué tipo de diferencia se repite y en qué técnico

**Lo que te llevas:** Cada serial tiene siempre un lugar conocido: bodega, camioneta, casa del cliente o de vuelta; la orden es lo que lo mueve.

## Parte 4 · Cerrar bien

Una orden cerrada con datos malos es la falla de mañana: códigos de cierre que sirvan, una auditoría que encuentre lo que importa y garantías que digan quién paga.

### 10. El cierre: códigos de cierre, códigos de causa y datos que sirvan

Qué se registra al terminar cada visita, cómo se diseñan los códigos de cierre y de causa, y por qué un catálogo malo arruina todos los indicadores.

- La analogía del parte médico: diagnóstico, tratamiento y recomendación, no «paciente atendido»
- Código de cierre (qué pasó con la orden) y código de causa (qué tenía la falla)
- Diseñar el catálogo: pocos códigos, sin «otros», jerárquicos y con definición escrita
- Causas de la red, del equipo, de la instalación, de la casa del cliente y sin falla encontrada
- Validaciones al cerrar: sin serial no se cierra una instalación, sin foto no se cierra una reparación
- Cerrar con lo que vuelve al resto: estado al CRM, consumo al inventario, resultado al OSS
- Cuando el código está mal: corregir después y dejar la huella

**Laboratorios**

- Diseña el catálogo: agrupa cuarenta descripciones de cierre escritas por técnicos en códigos y mira cuántas caen en «otros» y qué indicador se vuelve imposible de calcular
- Cierre con validaciones: intenta cerrar órdenes con datos faltantes en la app simulada y mira qué regla te detiene

**Lo que te llevas:** El código de cierre se diseña pensando en la pregunta que se le va a hacer después: qué falla, dónde y por qué.

### 11. Auditoría de calidad: fotos revisadas, visitas de control y encuestas

Cómo se revisa que el trabajo quedó bien sin volver a cada casa: muestreo de órdenes, revisión de fotos, visitas de auditoría y la voz del cliente.

- La analogía del inspector de obra: no revisa cada ladrillo, pero sabe dónde mirar
- Qué se audita: instalación prolija, mediciones, fotos, materiales y trato al cliente
- Revisión de fotos: listas de chequeo, rechazos y la ayuda de la visión por computador (en «Visión por computador»)
- Muestreo: cuántas órdenes revisar por técnico y por contratista (la teoría está en «Muestreo y control de calidad»)
- Visitas de auditoría en campo y la orden de corrección
- Encuestas al cliente después de la visita: cuándo preguntar y qué hacer con la nota (el envío es del CRM)
- El puntaje de calidad por técnico y por contratista

**Laboratorios**

- Revisor de fotos: revisa veinte fotos de cierre de Las Acacias con una lista de chequeo, aprueba o rechaza y compara tu criterio con el de otro auditor
- ¿Cuántas audito?: mueve el tamaño de la muestra y la tasa de errores real de un contratista, y mira con qué probabilidad lo detectas

**Prácticas**

- Con Python, sortea la muestra de auditoría semanal por contratista con más peso a los que tuvieron rechazos. Qué observar: cuántas órdenes se revisan y cuántos errores se encuentran frente a un muestreo parejo

**Lo que te llevas:** La calidad se audita con una muestra que se mueve hacia donde están los problemas, y cada hallazgo vuelve como corrección y como capacitación.

### 12. Garantías: del equipo, de la mano de obra y el reclamo al fabricante

Cómo se decide si una visita está en garantía, quién paga, qué cambia en la orden y cómo se devuelve el equipo fallado al fabricante.

- La analogía de la garantía del electrodoméstico: el fabricante responde por el aparato, el instalador por cómo lo dejó
- Garantía del equipo y garantía de la mano de obra: plazos, condiciones y exclusiones
- Cómo se determina: fecha de instalación, serial, técnico que la hizo y código de causa
- Quién paga: el operador, el contratista que instaló o el fabricante
- La orden de garantía: prioridad, costo cero para el cliente y cargo al responsable
- El RMA: devolver el equipo fallado al fabricante, seguirlo y recibir el reemplazo
- La decisión del CRM ante el cliente (en «CRM») y el registro contable del reclamo (en «ERP»)

**Laboratorios**

- ¿Está en garantía?: abre órdenes de clientes de Las Acacias con distintas fechas de instalación, causas y técnicos, y mira qué garantía aplica, quién paga y a quién se carga
- El viaje del RMA: sigue un lote de ONT falladas desde la casa del cliente hasta el fabricante y de vuelta, y mira cuánto tiempo y cuánto stock queda inmovilizado

**Prácticas**

- Escribe en Python las reglas de garantía de Fibra Ejemplo (equipo y mano de obra) y pruébalas con pytest sobre casos límite. Qué observar: qué pasa el día exacto en que vence el plazo

**Lo que te llevas:** La garantía se decide con datos de la orden original: serial, fecha, técnico y causa; sin ellos, siempre paga el operador.

## Parte 5 · Medir y mejorar

Las reincidencias a fondo y los indicadores que dicen si el servicio en campo funciona, y cómo se usan para pagar, capacitar y corregir.

### 13. Reincidencias: cuando hay que volver a la misma casa

Reincidencia de reparación, falla temprana de instalación y visitas repetidas: cómo se definen, cómo se calculan y por qué una ventana distinta cambia el ranking.

- La analogía del mecánico que te devuelve el auto con el mismo ruido
- Tres reincidencias distintas: reparación que vuelve, instalación con falla temprana y visitas repetidas por cualquier motivo
- La ventana: 7, 15 o 30 días, contados desde el cierre
- Misma causa o cualquier causa: lo que cada criterio mide y lo que esconde
- A quién se atribuye: la primera visita, el último técnico o el contratista
- Exclusiones: averías masivas, daño del cliente y órdenes que no se podían resolver en una visita
- Cortar por técnico, contratista, zona, tipo de orden y modelo de equipo
- El uso de la reincidencia ante el cliente (alerta, prioridad, retención) está en «CRM»; aquí, en la operación

**Laboratorios**

- La tasa de reincidencia: mueve la ventana (7, 15, 30 días), el criterio (misma causa o cualquiera) y las exclusiones, y mira cómo cambia la tasa y el ranking de técnicos y contratistas
- La avería que ensucia: agrega una avería masiva en la central Norte y mira cuántas reincidencias falsas aparecen si no se excluye

**Prácticas**

- Con un historial simulado de órdenes de Fibra Ejemplo, calcula en Python con `pandas` la reincidencia de reparación y la falla temprana de instalación por técnico y por zona. Qué observar: cuántos técnicos cambian de puesto en el ranking al pasar de 7 a 30 días

**Lo que te llevas:** La reincidencia es una definición antes que un número: ventana, criterio, atribución y exclusiones se escriben y se publican antes de medir.

### 14. De la reincidencia a la causa raíz: pagar, capacitar y corregir

Cómo se busca por qué se vuelve, cómo se usa la reincidencia en el pago a contratistas y cómo se convierte en capacitación y en cambios del proceso.

- La analogía del médico que no solo receta: pregunta por qué el paciente vuelve cada mes
- Buscar la causa raíz: los cinco porqués, el diagrama de Pareto y el de espina de pescado
- Causas que no son del técnico: un modelo de ONT defectuoso, una caja de manzana con humedad, un paso del checklist que falta
- El pago a contratistas: baremo por tipo de orden, bonos por calidad y descuentos por reincidencia y garantía
- Cuando la reincidencia se juega con el código de cierre: incentivos que esconden la falla
- Capacitar con datos: el técnico que falla en conectorización y el que falla en la configuración del Wi-Fi
- Cerrar el lazo: cambio de procedimiento, de material o de proveedor, y medir si funcionó

**Laboratorios**

- Pareto de causas: filtra las reincidencias de un mes por zona, técnico y modelo de equipo, y encuentra la causa que explica la mitad de las visitas repetidas
- Liquidación del contratista: arma el pago mensual de un contratista con baremo, bonos y descuentos por reincidencia, y mira cómo cambia su conducta si el descuento es muy bajo o muy alto

**Prácticas**

- Con `pandas`, cruza las reincidencias con el modelo de equipo y la caja de manzana, y genera un Pareto de causas. Qué observar: si la primera causa es de una persona, de un equipo o de un lugar

**Lo que te llevas:** Una reincidencia no es una culpa sino una pista: se sigue hasta la causa, y el pago y la capacitación premian arreglar, no esconder.

### 15. Indicadores: SLA, primera visita, productividad y costo por orden

Los números que dicen si el servicio en campo funciona: tiempos de instalación y reparación, cumplimiento de cita, resolución en la primera visita, productividad, costo y backlog.

- La analogía del tablero del auto: velocidad, combustible y temperatura, no cien luces
- Tiempos: de la venta a la instalación y del reclamo a la reparación, contra el SLA comprometido (el SLA del servicio de red está en «OSS»)
- Cumplimiento de cita: llegar dentro de la ventana
- Resolución en la primera visita y su relación con la reincidencia
- Productividad: órdenes por técnico y por día, tiempo productivo frente a traslados
- Costo por orden: mano de obra, traslado, materiales y visitas fallidas
- Backlog: las órdenes que esperan, su edad y su tendencia
- Indicadores que se contradicen: más órdenes por día y más reincidencias

**Laboratorios**

- Tablero de campo: mira los indicadores de un mes de Fibra Ejemplo por zona y por contratista, y encuentra la zona que cumple el SLA a costa de la reincidencia
- El backlog crece: mueve la demanda diaria y la capacidad, y mira cuántos días tarda el backlog en salirse del SLA y en volver

**Prácticas**

- Con `pandas`, calcula los indicadores de un mes a partir de las órdenes y sus eventos de estado, y arma un tablero simple. Qué observar: qué indicador cambia más si los tiempos se cuentan en horas hábiles o corridas

**Lo que te llevas:** Cada indicador se lee junto a su contrapeso: velocidad con reincidencia, productividad con calidad, costo con satisfacción.

## Parte 6 · Integrar y construir

El FSM conectado con el resto del operador y construido pieza por pieza: el modelo, la máquina de estados, la API, la app sin conexión y sus pruebas.

### 16. Integraciones: el FSM entre el CRM, el OSS, el NMS y el ERP

De dónde llega cada orden, qué estado vuelve a cada sistema, cómo una avería masiva agrupa órdenes y cómo se le avisa al cliente que el técnico va en camino.

- La analogía de la central de despachos de taxis: recibe pedidos de muchas ventanillas y avisa a cada una cuando el auto llega
- Desde el CRM: el caso que crea la orden y el estado que vuelve a la ficha del cliente (en «CRM»)
- Desde el OSS: la tarea de campo dentro de la orden de servicio y el resultado que la destraba (en «OSS»)
- Desde el NMS: el ticket técnico que pide una visita y la avería masiva que agrupa o suspende órdenes (en «NMS»)
- Hacia el ERP: consumo de materiales, equipos recuperados y liquidación de contratistas (en «ERP»)
- «El técnico va en camino»: el FSM calcula la hora estimada y el CRM envía el aviso
- Identificadores comunes, eventos y qué pasa cuando un sistema no responde

**Laboratorios**

- Sigue la orden entre sistemas: un cliente reclama, el NMS detecta una avería masiva y el FSM agrupa las órdenes; mira qué mensaje viaja a cada sistema y qué ve el cliente
- El aviso a tiempo: mueve el retraso del técnico y la regla de aviso, y mira cuándo recibe el cliente «va en camino» y cuántos «¿dónde está el técnico?» llegan al call center

**Lo que te llevas:** El FSM no guarda copias de lo que no es suyo: recibe la orden con un identificador común, publica cada cambio de estado y deja que cada sistema actúe.

### 17. Construir un FSM: modelo de datos, máquina de estados, API y eventos

Las tablas, la máquina de estados de la orden, la API que la expone y los eventos que publica, con Python y un esqueleto que se completa en el capítulo.

- Las entidades: orden, visita, técnico, habilidad, zona, ventana, material, serial y evidencia (el SQL a fondo está en «Bases de datos»)
- La máquina de estados en código: transiciones permitidas, guardas y efectos
- La historia de cada orden: guardar los eventos y no solo el último estado
- La API: crear, agendar, asignar, cerrar y consultar órdenes (el diseño de APIs en general está en «Backend y APIs»)
- Publicar eventos: cola de mensajes y el patrón de bandeja de salida para no perder ninguno
- Idempotencia: la misma orden enviada dos veces por el CRM es una sola orden
- Construir o comprar: lo que traen Salesforce Field Service, ServiceNow, Dynamics 365, Oracle Field Service, Odoo y ERPNext, y lo que siempre hay que construir

**Laboratorios**

- Esquema vivo: haz clic en una orden de Las Acacias y recorre sus tablas relacionadas: visitas, técnico, materiales, seriales y evidencias
- Eventos perdidos: corta la cola de mensajes a mitad de un cierre y compara qué recibe el CRM con y sin bandeja de salida

**Prácticas**

- Con FastAPI y SQLite, construye la API de órdenes con la máquina de estados y la historia de eventos, y prueba las transiciones prohibidas. Qué observar: qué responde la API al cerrar una orden que nunca pasó por «en sitio»
- Lee en GitHub el modelo de datos del módulo abierto de servicio en campo de la OCA para Odoo (`fieldservice`: órdenes, ubicaciones, trabajadores y etapas), sin instalar nada, y compáralo con tus tablas. Qué observar: qué parte de tu modelo trae ya resuelta y qué tendrías que agregar

**Lo que te llevas:** La orden es una máquina de estados con historia: las reglas viven en un solo lugar y cada cambio sale como evento.

### 18. La app sin conexión por dentro, las pruebas y la puesta en marcha

Cómo se programa una app que trabaja sin señal y resuelve conflictos al sincronizar, cómo se prueba un FSM de punta a punta y cómo se pone en marcha sin detener la calle.

- La base de datos en el teléfono y la cola de cambios pendientes (las apps móviles a fondo están en «Aplicaciones móviles»)
- Sincronizar: qué se baja, qué se sube y en qué orden
- Conflictos: el despachador reasigna la orden que el técnico ya está cerrando sin señal
- Fotos pesadas: subirlas por partes y reintentar sin duplicar
- Probar un FSM: reglas de asignación, máquina de estados, rutas y sincronización con redes que fallan
- Datos de prueba realistas: un barrio, un mes de órdenes y técnicos simulados
- Poner en marcha: piloto en una zona, migrar las órdenes abiertas y convivir con el sistema anterior

**Laboratorios**

- Conflicto de sincronización: el técnico cierra sin señal mientras el despachador reasigna la misma orden; elige la regla de resolución y mira qué queda en el servidor y qué ve cada uno
- Piloto en Las Acacias: mueve el tamaño del piloto y la fecha de corte, y mira cuántas órdenes abiertas hay que migrar y cuántas quedan en dos sistemas

**Prácticas**

- Con Python, simula la sincronización de tres teléfonos contra la API del capítulo anterior con cortes de red al azar y verifica que ninguna orden se pierda ni se duplique. Qué observar: qué cambios llegan fuera de orden y cómo los resuelve la regla elegida

**Lo que te llevas:** La app guarda primero, sincroniza después y resuelve los conflictos con reglas escritas; el sistema se prueba con la red cayéndose, porque así es la calle.

---

# Del caso a la casa del cliente: qué es un sistema de servicio en campo

*Entre la venta y el cliente navegando hay una persona con una camioneta y una ventana de cita. Este capítulo presenta el sistema que decide quién va, cuándo, con qué y cómo se cierra cada visita, y dibuja su frontera con el CRM, el OSS, el NMS y el ERP.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html.

Es martes, son las 7:30 y Ismael ya está sentado frente a tres pantallas en la central Norte de Fibra Ejemplo. Es el despachador de la zona: la persona que reparte el trabajo de la calle. En la pantalla del medio tiene el mapa del barrio Las Acacias con 30 puntos de colores: veinte instalaciones nuevas, ocho reparaciones y dos retiros de equipos. En la de la izquierda, una fila por técnico, con sus horas del día. En la de la derecha, las alertas.

A las 8:40 aparece la alerta número 31. Un camión de mudanzas enganchó el cable aéreo que llega a la caja de la manzana 27 y lo cortó: las casas conectadas a esa caja se quedaron sin servicio. Veinte minutos después, un vecino llama al centro de atención y lo atiende Lucía. Para entonces el sistema ya sabe que no hace falta mandar a nadie a su casa: hace falta una cuadrilla con equipo de empalme frente a la caja, y le toca a Ismael conseguirla sin que se caigan las citas de la mañana.

Lo que Ismael tiene delante es un **FSM** (*Field Service Management*, gestión de servicio en campo): el sistema que organiza el trabajo de las personas que salen a la calle. Este curso lo recorre entero, desde el tipo de orden hasta la reincidencia, y muestra cómo se construye uno. Este primer capítulo dibuja el mapa: qué hace, qué no hace, quién lo usa y cómo se ve un día de trabajo en Las Acacias.

## La torre de control

> **Imagínalo así.** Piensa en la torre de control de un aeropuerto. La torre no fabrica aviones ni vende pasajes; tampoco carga las maletas ni cobra el combustible. Lo que hace es decidir quién despega, cuándo y por qué pista, y seguir a cada avión hasta que aterriza. Si una pista se cierra por una tormenta, rehace el plan en minutos. Y cuando el avión llega, anota la hora real de llegada, porque con esas horas se mide si el aeropuerto cumple.

Un FSM es la torre de control del trabajo en la calle. No vende el servicio, no configura la red, no factura ni compra los equipos. Decide **quién va, cuándo, con qué y cómo quedó** cada visita, y sigue cada una desde que se crea hasta que se cierra.

La unidad de trabajo del FSM es la **orden de trabajo** (*work order*): una visita de un técnico a un lugar para hacer algo concreto. Instalar la ONT de una casa nueva es una orden de trabajo. Cambiar un latiguillo pisado también. Empalmar un cable cortado en la calle, también. Cada orden tiene una dirección, una ventana de tiempo, una habilidad que hace falta, unos materiales y, al final, un resultado.

El mercado le da al sistema dos nombres que conviene reconocer. **FSM** es el más común entre los proveedores de software. **WFM** (*Workforce Management*, gestión de la fuerza de trabajo) es el que usan muchos operadores de telecomunicaciones para el mismo sistema, aunque en un centro de llamadas WFM quiere decir otra cosa: planificar los turnos de los agentes. En este curso decimos FSM.

*Diagrama: **Dónde estamos.** Tres franjas. Arriba, los sistemas del negocio que piden trabajo al FSM: el CRM, con el caso del cliente; el OSS, con la orden de servicio; el sistema de tickets y el NMS, con la falla técnica. Al centro, el FSM, que convierte cada pedido en una orden de trabajo, la agenda y la despacha; a su derecha, el ERP, que recibe lo que se consumió y lo que hay que pagar. Abajo, la calle: la app del técnico y la casa del cliente. Las flechas que bajan son pedidos de visita; las que suben, resultados. Este curso vive en la caja del centro y en la app.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-1))

## Lo que hace un FSM

Un FSM hace ocho trabajos. Cada uno tiene su capítulo en el curso, y conviene verlos juntos una vez, en el orden en que le pasan a una visita.

**Antes de salir:**

1. **Órdenes de trabajo.** Recibe el pedido de otro sistema y lo convierte en una orden con su tipo: instalación, reparación, retiro y los demás del [capítulo 2](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html). Cada tipo trae su plantilla de datos obligatorios, su duración y su habilidad. El [capítulo 3](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html) sigue a la orden por sus estados.
2. **Agenda.** Calcula cuántas visitas caben por zona, por habilidad y por **franja** o **ventana de cita** (*time slot*), el intervalo de horas en que el técnico se compromete a llegar, y le ofrece al cliente solo las que se pueden cumplir ([capítulo 4](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)).
3. **Despacho.** Asigna cada orden a una persona que sepa hacerla, que esté en la zona y que tenga tiempo (capítulo 5). En inglés se dice *dispatch*, y de ahí sale **despachador** (*dispatcher*), el puesto de Ismael.
4. **Rutas.** Ordena las visitas del día de cada técnico para cumplir las ventanas manejando lo menos posible (capítulo 6).

**En la casa del cliente:**

5. **La app del técnico.** Lleva la orden al teléfono del técnico, lo guía con una lista de pasos, recoge fotos, mediciones y la firma del cliente, y funciona sin señal (capítulos 7 y 8).
6. **Materiales en campo.** Sabe qué lleva cada camioneta, descuenta lo que se instala y sigue lo que se retira, serial por serial (capítulo 9).

**Después:**

7. **Cierre.** Registra qué pasó con códigos que sirvan para medir, y devuelve el resultado al sistema que pidió la visita (capítulo 10).
8. **Calidad.** Revisa una muestra del trabajo, decide garantías, mide las reincidencias y los indicadores (capítulos 11 a 15).

*Diagrama: **Los ocho trabajos de un FSM en la vida de una visita.** De izquierda a derecha, tres tramos: antes de salir (órdenes, agenda, despacho y rutas), en la casa del cliente (app del técnico y materiales) y después (cierre y calidad). Cada trabajo lleva el número de capítulo donde se ve a fondo. La flecha de abajo vuelve del final al principio: lo que la calidad descubre (una reincidencia, un paso del checklist que falta) cambia cómo se crean y se agendan las órdenes siguientes.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-2))

Fíjate en que solo dos de los ocho trabajos ocurren en la casa del cliente. El resto pasa en una oficina o dentro del sistema. Por eso un FSM malo se nota en la calle aunque su problema esté en otra parte: un técnico que llega tarde casi nunca es un técnico lento, sino una ruta mal hecha o una agenda que prometió más de lo que había.

Si alguna vez miraste el código abierto de un FSM, ya viste estos trabajos con otros nombres. La siguiente práctica lo muestra en un proyecto real.

### Práctica (en el navegador): Los módulos de un FSM de código abierto

La **OCA** (*Odoo Community Association*, asociación de la comunidad de Odoo) mantiene en GitHub un FSM abierto para Odoo, dividido en módulos. Vas a mirar la lista, sin instalar nada, y ubicar cada módulo en uno de los ocho trabajos.

1. Abre `https://github.com/OCA/field-service/tree/18.0` en el navegador. Cada carpeta que empieza por `fieldservice` es un módulo.
2. Busca estos: `fieldservice`, `fieldservice_calendar`, `fieldservice_skill`, `fieldservice_route`, `fieldservice_stock`, `fieldservice_stage_validation`, `fieldservice_equipment_warranty` y `fieldservice_subcontracting`. El nombre en inglés suele bastar: *calendar* es calendario, *skill* es habilidad, *route* es ruta, *stock* es inventario, *warranty* es garantía, *subcontracting* es subcontratación.
3. Anota al lado de cada uno a cuál de los ocho trabajos corresponde.
4. Busca ahora `fieldservice_crm`, `fieldservice_account` y `fieldservice_sale`. Abre el `README.rst` de uno de ellos y lee el primer párrafo.

**Qué observar:** el módulo base, `fieldservice`, solo trae las órdenes, los lugares y los técnicos; la agenda, las rutas, las habilidades y el inventario son módulos aparte que cada empresa agrega según lo que necesita. Los tres módulos del último paso no agregan funciones de campo: son **puentes** hacia el CRM, la contabilidad y las ventas, porque esas cosas viven en otros sistemas. Es la misma frontera que dibuja la sección siguiente.

## Lo que no hace

Tan importante como saber qué hace el FSM es saber qué no hace. Un operador tiene otros sistemas, cada uno dueño de un dato, y el FSM les pide o les entrega cosas sin quedarse con ellas.

| Sistema | De qué es dueño | Qué le pide o le entrega al FSM | Curso |
|---|---|---|---|
| **CRM** (*Customer Relationship Management*, gestión de la relación con el cliente) | El caso del cliente, su ficha y los avisos que recibe | Pide una visita cuando un caso la necesita; recibe el estado de la orden para mostrarlo y avisarle al cliente | [Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html) |
| **OSS** (*Operations Support Systems*, sistemas de soporte a la operación) | La orden de servicio, el inventario de red y la activación | Pide la tarea de campo de un alta o una baja; recibe el serial instalado, el puerto usado y la potencia medida | [OSS](https://aaramirez.github.io/oss/temario.html) |
| **NMS** (*Network Management System*, sistema de gestión de red) y sistema de tickets | Las alarmas de la red y el ticket técnico de cada falla | Pide la visita de reparación; recibe el resultado para resolver el ticket | [NMS](https://aaramirez.github.io/nms/temario.html) |
| **ERP** (*Enterprise Resource Planning*, planificación de recursos de la empresa) | La contabilidad, las compras y el costo de cada equipo | Recibe los materiales consumidos, los equipos recuperados y las órdenes para pagar a los contratistas | [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html) |

Una forma fácil de recordar la frontera: **el FSM es dueño de la visita, no del cliente, ni de la red, ni del dinero.** Sabe que Jorge instaló la ONT `EJMP0001A2B3` en la casa 14 de la calle Los Sauces a las 9:50 y que midió −21,3 dBm. No sabe cuánto paga Elena por mes (eso es del CRM y de la facturación), no autoriza la ONT en la OLT (eso lo hace la activación del OSS) y no sabe cuánto costó el equipo (eso es del ERP).

Tres casos se confunden siempre, y conviene separarlos ya:

- **«Avisar al cliente que el técnico va en camino».** El FSM calcula la hora estimada de llegada, porque conoce la ruta; el CRM manda el mensaje, porque es dueño del canal con el cliente. El capítulo 16 lo arma completo.
- **«Activar la ONT».** El técnico la conecta y escanea el serial en su app; el FSM pasa el dato; la activación la hace el OSS hablando con la OLT. El capítulo 8 muestra cómo se ve desde la app.
- **«Pagarle al contratista».** El FSM sabe cuántas órdenes cerró cada cuadrilla y con qué calidad; el pago lo registra el ERP.

*Diagrama: **La reparación de Carmen, de sistema en sistema.** Cinco participantes: Carmen, el CRM, el sistema de tickets, el FSM y la app del técnico; el tiempo corre hacia abajo. En la atención (① y ②), Carmen llama porque su ONT tiene la luz roja, y el CRM abre un caso y, con él, un ticket técnico. En la agenda (③ a ⑤), el ticket pide una visita, el FSM ofrece las franjas libres a través del CRM y reserva la que Carmen elige. En la visita (⑥ y ⑦), la orden llega a la app del técnico, que la cierra con la causa (un latiguillo pisado), la potencia y las fotos. En el cierre (⑧ y ⑨), el FSM avisa al sistema de tickets, que resuelve el ticket, y el CRM se lo cuenta a Carmen. A la derecha, el dueño de cada fase: el FSM solo es dueño de las dos del medio.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-3))

Ahora pruébalo tú. Algunas tareas son obvias; otras, como el aviso de «va en camino» o el descuento de la ONT del stock, son justo las que se discuten en las reuniones.

> **Laboratorio interactivo: ¿Quién lo hace?**
>
> Quince tareas de un operador de fibra, cada una con cinco botones: CRM, OSS, FSM, NMS y tickets, ERP. Asigna cada tarea al sistema que es su dueño y aprieta «Revisar». Las que fallas muestran por qué eran de otro. Fíjate en cuántas son del FSM y en qué se parecen.
>
> Cada tarea tiene un solo dueño, aunque otros sistemas la consulten o participen.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-lab-1

## La fuerza de campo vista desde el OSS

El curso [OSS](https://aaramirez.github.io/oss/temario.html) dedica su capítulo 9, [«La fuerza de trabajo en campo»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html), a este mismo sistema, pero visto desde afuera: como un paso dentro de la orden de servicio. Ahí, el alta de Carmen (`OS-77120`) genera una orden de trabajo, el sistema de campo le ofrece una ventana de 9 a 12 el jueves, Jorge instala y, cuando cierra con el serial y la potencia, el gestor de órdenes recién entonces dispara la activación. Para el OSS, el FSM es una caja que recibe una tarea y devuelve datos.

El curso [Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/temario.html) hace lo mismo desde más lejos: en su [capítulo 7](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html), el FSM es una ficha del mapa del operador, dueño de las órdenes de trabajo, las citas y las evidencias de la visita, que habla con el gestor de órdenes, el sistema de tickets, el inventario, el ERP y el bus de eventos.

Este curso abre esa caja. Lo que en el OSS es una flecha («agendar la visita») aquí es un capítulo con tres laboratorios; lo que en la arquitectura es una línea («recibe las evidencias»), aquí es una app que funciona sin señal y un catálogo de códigos de cierre.

## Las personas

Un FSM lo usan siete papeles distintos, y cada uno ve una parte. En Fibra Ejemplo tienen nombre:

- **El cliente.** Elige su cita, abre la puerta y firma la conformidad. Ve una franja, un aviso de «va en camino» y, al final, una encuesta. En este curso aparecen Elena (casa 14 de la calle Los Sauces, la primera clienta del barrio) y Carmen (casa 214), entre otros.
- **El agente de atención.** Abre el caso y, si hace falta visita, la pide y le ofrece al cliente las franjas libres. Lucía atiende la cola de Fibra Ejemplo en Contacto Uno, el centro de contacto tercerizado. Ve el estado de la orden desde el CRM, no desde el FSM.
- **El despachador.** Ismael, en la central Norte. Asigna las órdenes, rehace el plan cuando entra una urgencia y vigila los atrasos. Es el usuario más intenso del sistema: lo tiene abierto todo el día.
- **El técnico.** Jorge, técnico propio que instala; Marta, de otra cuadrilla propia; Raúl, que solo hace reparaciones y retiros, y otros tres técnicos propios que aparecen en el día de ejemplo. Ven el FSM a través de la app: su lista del día, la ruta y la orden abierta.
- **El supervisor de campo.** Leonor supervisa a las cuadrillas de la zona Norte. Revisa el avance del día, aprueba excepciones (una orden que se cierra sin foto porque el cliente no lo permitió) y acompaña a los técnicos nuevos.
- **El contratista.** Cuadrillas del Valle, una empresa contratista con dos cuadrillas en Las Acacias, las de Hugo y Ramón. Ve solo las órdenes que le asignan, con los datos justos para hacerlas, y cobra por orden cerrada.
- **El auditor de calidad.** Revisa una muestra de las fotos y de las mediciones, sale a visitas de control y lleva el puntaje de cada técnico y de cada contratista. En Fibra Ejemplo esa coordinación también es de Leonor.

*Diagrama: **Siete papeles alrededor de una orden.** En el centro, una orden de trabajo de instalación. Alrededor, los siete papeles con su nombre en Fibra Ejemplo, la pantalla que usan y la acción principal que hacen sobre la orden: el cliente elige la cita y firma; la agente la pide desde el CRM; el despachador la asigna; el técnico la ejecuta en la app; la supervisora aprueba excepciones; el contratista la recibe filtrada; la auditoría de calidad, que también coordina Leonor, revisa una muestra. Los papeles de arriba tocan la orden antes de la visita; los de abajo, durante y después.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-4))

Que cada papel vea solo su parte no es un capricho: es una decisión de diseño. El contratista no necesita ver el plan del cliente ni su historia de pagos; el técnico no necesita ver las órdenes de los demás; el agente no necesita mover órdenes entre técnicos. Darle a cada uno lo justo protege los datos del cliente y evita errores. El capítulo 5 vuelve sobre lo que el contratista ve del sistema.

## Plataformas del mercado

Casi ningún operador escribe su FSM desde cero. Hay plataformas comerciales y abiertas que traen resueltos los ocho trabajos, en distinto grado. Estos son **ejemplos públicos del mercado**, no recomendaciones ni lo que usa ningún operador en particular:

| Plataforma | Tipo | Qué la distingue |
|---|---|---|
| Salesforce Field Service | Comercial, en la nube | Vive dentro del CRM de Salesforce: el caso y la orden de trabajo comparten base de datos |
| ServiceNow Field Service Management | Comercial, en la nube | Viene del mundo de los tickets y de la gestión de servicios de TI |
| Microsoft Dynamics 365 Field Service | Comercial, en la nube | Parte de la familia Dynamics, con su CRM y su ERP |
| Oracle Field Service | Comercial, en la nube | Conocida por su motor de agenda y de rutas |
| Odoo Field Service | Abierta (comunidad) y comercial | La versión de la OCA, de la práctica anterior, es código abierto y se instala por módulos |
| ERPNext | Abierta | Un ERP abierto con visitas de mantenimiento y órdenes de servicio |

Todas comparten el mismo esqueleto: órdenes con estados, recursos con habilidades, una agenda, una app móvil y conectores hacia otros sistemas. Cambian en cuánto trae cada una resuelto, en cómo se integra con lo que el operador ya tiene y en el precio, que suele cobrarse por técnico y por mes. El capítulo 17 vuelve sobre la decisión de construir o comprar, con lo que siempre hay que construir aunque se compre.

> **En la práctica.** Si trabajas en atención, la próxima vez que un cliente pregunte «¿a qué hora viene el técnico?», fíjate de dónde sale la respuesta de tu pantalla: es el FSM hablando a través del CRM. Si la franja que le ofreces desaparece mientras hablas, no es un error: otro agente o el propio cliente en la web tomó el último cupo. Si trabajas en finanzas, el costo de una instalación no termina en la ONT: incluye las horas de técnico, el traslado y, sobre todo, las visitas que hay que repetir. Y si trabajas en sistemas, la regla de la frontera ahorra discusiones: antes de agregar un campo al FSM, pregunta de quién es ese dato.

## Un día de Fibra Ejemplo en Las Acacias

Volvamos al martes de Ismael, el 10 de noviembre. Las Acacias es un barrio de 512 casas en 32 manzanas de 16 casas, atendido desde la central Norte, a unos tres kilómetros. Fibra Ejemplo lo tiene encendido desde hace unos meses y vende planes de 200 y 500 Mbps. Para el despacho, el barrio se parte en dos zonas: ACA-1, las manzanas 1 a 16, al norte, y ACA-2, las manzanas 17 a 32, al sur.

Ese martes trabajan en el barrio ocho técnicos. Seis son propios de Fibra Ejemplo: Jorge y Marta, que instalan y reparan; Raúl, que solo hace reparaciones y retiros; Camila, que hace de todo; Ernesto, que repara y además sabe empalmar, y Lorena, que instala. Los otros dos, Hugo y Ramón, son las dos cuadrillas de Cuadrillas del Valle. El turno de los propios va de 8:00 a 17:00, con una hora de almuerzo; el de los contratistas, de 7:00 a 16:00. Las citas se ofrecen en tres ventanas: de 8 a 11, de 11 a 14 y de 14 a 17.

El día tiene 31 órdenes:

- **Veinte instalaciones.** Clientes nuevos que contrataron la semana anterior y eligieron su ventana. Cada una toma, en promedio, una hora y media en la casa.
- **Ocho reparaciones.** Clientes que llamaron por una falla que no se pudo resolver a distancia. Unos 45 minutos en promedio.
- **Dos retiros.** Clientes que se dieron de baja y tienen que devolver la ONT. Veinte minutos cada uno.
- **Una avería.** El cable aéreo de la caja `NAP-ACA-27`, cortado a las 8:40, que dejó sin servicio a unos ocho clientes. No es una visita a una casa: es un empalme en la calle, frente a la caja, y lo hace la cuadrilla de planta externa de la central Norte, que no es de las ocho del barrio.

Entre una visita y la siguiente, dentro del barrio, el técnico tarda unos quince minutos en llegar, estacionar y bajar las herramientas.

*Diagrama: **El martes en horas.** Una barra con el trabajo de los ocho técnicos, a escala: las veinte instalaciones suman 30 horas en las casas; las ocho reparaciones, 6; los dos retiros, menos de una; y los traslados entre las 30 visitas, a quince minutos cada uno, 7 horas y media más. En total, unas 44 horas. La línea rosada es la capacidad: ocho técnicos por ocho horas son 64. Las 20 horas que sobran no se regalan: son la reserva para las reparaciones que entran durante el día, para las visitas que se alargan y para el mantenimiento preventivo, que llena los huecos (capítulo 4). Abajo, aparte, la avería: unas 3 horas de empalme de la cuadrilla de planta externa.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-diagrama-5))

La avería es la que pone a prueba al sistema. El NMS ve caer a la vez todas las ONT de una caja, el sistema de tickets abre un ticket masivo y le pide al FSM **una sola** orden de trabajo, aunque llamen ocho clientes. Si cada llamada creara su propia orden, Ismael tendría ocho visitas a casas donde no hay nada que arreglar. Las llamadas de los clientes, como la que atendió Lucía, se cuelgan como hijas del ticket masivo y no generan visitas. A media mañana, el empalme termina, las ONT vuelven y el FSM avisa al ticket, que se resuelve y le avisa al CRM.

Mira el día entero, desde que se crean las órdenes hasta que se cierran.

> **Laboratorio interactivo: Un día en el mapa**
>
> El mapa de Las Acacias con las 31 órdenes del martes. Aprieta «Reproducir» o mueve el reloj entre las 7:00 y las 19:00, y mira cómo cada orden pasa de agendada a asignada, en camino, en sitio y completada. Detén el reloj y toca un punto para ver en qué estado está esa orden y quién la tiene. Fíjate en qué pasa a las 8:40 en la manzana 27, y en los técnicos que tienen más trabajo del que cabe en sus franjas: llegan tarde y alguno termina pasadas las 17:00.
>
> Toca un punto (o selecciónalo con Tab y Enter) para ver su orden. Los tiempos son los promedios de Fibra Ejemplo: 15 minutos de traslado, hora y media por instalación, 45 minutos por reparación y 20 por retiro, con una hora de almuerzo. Las órdenes y sus horas son las del martes 10 de noviembre en los datos del código de ejemplo del curso; algunas terminan después de las 17:00 porque la asignación manual le dio a alguien más visitas de las que cabían.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/01-que-es-un-fsm.html#01-lab-2

Al final del día, las 31 órdenes están completadas. Es un buen martes, y no siempre es así: en un mes normal, una de cada catorce instalaciones encuentra al cliente ausente y algunas reparaciones quedan esperando un repuesto. Leonor revisa en la tarde una muestra de las fotos de cierre. Las órdenes que no se completan a la primera, y lo que encuentra esa muestra, son justamente de lo que tratan los capítulos siguientes.

> **Un caso real.** Un operador FTTH de la región manejaba sus visitas con planillas y llamadas telefónicas: el despachador armaba el día en una hoja de cálculo, se lo dictaba por teléfono a cada técnico y anotaba los cierres cuando los técnicos volvían a llamar. Cuando una falla masiva entraba a media mañana, nadie sabía dónde estaba cada cuadrilla, y las llamadas de los clientes se convertían en visitas repetidas a casas que no tenían nada. Al implementar un FSM, lo primero que cambió no fue la productividad sino la información: por primera vez se supo a qué hora llegaba de verdad cada técnico y por qué se cerraba cada orden. Con eso se pudieron corregir la agenda y las rutas, y recién entonces subió el número de visitas por técnico.

La regla con la que trabaja Fibra Ejemplo, y con la que termina este capítulo, es la de la torre de control: **el FSM no es dueño del cliente ni de la red, sino de la visita.**

### Pruébate

- **¿Qué es una orden de trabajo y en qué se diferencia de una orden de servicio?**
  Respuesta: Una orden de trabajo es una visita: un técnico, un lugar, una hora y una tarea; vive en el FSM. Una orden de servicio es un cambio en los servicios del cliente (alta, cambio de plan, baja); vive en el OSS y puede generar o no una orden de trabajo.
- **Nombra los ocho trabajos de un FSM y di cuáles ocurren en la casa del cliente.**
  Respuesta: Órdenes de trabajo, agenda, despacho, rutas, app del técnico, materiales en campo, cierre y calidad. En la casa ocurren la app del técnico y los materiales; los demás pasan en la oficina o en el sistema.
- **¿Quién calcula y quién manda el aviso de «el técnico va en camino»?**
  Respuesta: El FSM calcula la hora estimada de llegada porque conoce la ruta; el CRM manda el mensaje porque es dueño del canal con el cliente.
- **Una ONT se instala en una casa. ¿Qué sistema la descuenta de la camioneta, cuál la activa en la red y cuál registra su costo?**
  Respuesta: El FSM la descuenta del stock de la camioneta; la activación del OSS la autoriza en la OLT; el ERP registra su costo.
- **¿Por qué una falla que deja sin servicio a ocho clientes de una misma caja debe generar una sola orden de trabajo?**
  Respuesta: Porque el trabajo es uno solo, en la calle (un empalme). Si cada llamada creara una orden, el FSM mandaría técnicos a ocho casas donde no hay nada que arreglar.
- **¿Por qué el contratista ve solo una parte de los datos de la orden?**
  Respuesta: Para proteger los datos del cliente y evitar errores: necesita la dirección, la tarea, la ventana y los materiales, no el plan, los pagos ni las órdenes de otros.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es una aplicación «en la nube» que se cobra por usuario y por mes, y qué cambia frente a instalar el sistema en servidores propios?
   Pista: busca «SaaS frente a instalación local».
2. ¿Qué hace la OCA y cómo se organiza una comunidad de código abierto alrededor de un producto comercial como Odoo?
   Pista: busca «Odoo Community Association».
3. ¿Qué mide un dBm y por qué la potencia que llega por la fibra es un número negativo?
   Pista: busca «dBm potencia óptica».
4. ¿Qué es un empalme por fusión y qué equipo usa la cuadrilla para hacerlo?
   Pista: busca «fusionadora de fibra óptica».
5. ¿Cómo sabe un sistema en qué orden deben ocurrir los pasos de un proceso que cruza varios sistemas?
   Pista: busca «orquestación y coreografía de servicios».

### Para saber más

- [La fuerza de trabajo en campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Vigilar, atender y reparar, capítulo 7 de Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html) · lectura
- [OSS, capítulo 36 de Cómo funciona un telco](https://aaramirez.github.io/telco/36-oss.html) · lectura
- [Field service: el FSM abierto de la OCA para Odoo (GitHub, inglés)](https://github.com/OCA/field-service) · código
- [Field service management (Wikipedia, inglés)](https://en.wikipedia.org/wiki/Field_service_management) · lectura

Lo que te llevas: **el FSM es dueño de la visita: quién, cuándo, con qué y cómo quedó; lo que pasa antes y después lo pide o lo entrega a otro sistema.**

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

---

# Agenda y capacidad: ventanas, cupos y citas que se cumplen

*Cuando la página le ofrece al cliente «jueves de 8 a 11», le está haciendo una promesa. Este capítulo muestra de dónde salen esas franjas: cuántas visitas caben por zona, por habilidad y por día, cuánto se guarda para lo urgente, cómo elige el cliente su cita y qué pasa cuando no abre la puerta.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html.

Un domingo a las nueve de la noche, una vecina de la manzana 4 de Las Acacias contrata Hogar 500 desde su teléfono. La página le muestra las franjas libres para la instalación: el lunes no hay nada, el martes solo queda la de 14 a 17 y el miércoles están las tres. Elige el martes. Nadie le explica por qué el lunes estaba vacío, pero hay una razón concreta: el lunes, en la zona norte del barrio, solo instalan Jorge y la mitad del día de Ramón, porque Camila no trabaja los lunes, y sus horas ya estaban vendidas.

Esa pantalla con franjas es la cara visible de la **agenda** (*scheduling*) del FSM. Detrás hay una cuenta que se hace cada vez que alguien pide una cita: cuántas horas de técnico hay en esa zona, ese día y con esa habilidad, cuántas ya están tomadas y cuántas se guardan para lo que no se puede agendar. Si la cuenta está bien hecha, la franja que se ofrece es una promesa que se cumple. Si está mal, el técnico llega tarde, o no llega, y el cliente lo recuerda.

## El consultorio médico

> **Imagínalo así.** Piensa en un consultorio con tres médicos. La recepcionista no inventa los turnos: sabe que cada médico atiende de 8 a 13, que una consulta dura veinte minutos y que hay que dejar un hueco por la mañana para las urgencias. Con eso sabe cuántos turnos puede dar cada día. Si un médico se va de vacaciones, desaparecen sus turnos; si las consultas de control duran el doble, caben la mitad. Y si un paciente no viene, el turno se pierde, salvo que alguien llame el día antes para confirmar y se lo pueda dar a otro.

El FSM hace el trabajo de esa recepcionista. Cada franja que ofrece es un **cupo** (*slot* o *booking slot*): un lugar en la agenda de una zona, para una habilidad, en un día y una ventana. Los cupos no se inventan: salen de los turnos de los técnicos, de lo que dura cada tipo de orden y de cuánto se guarda para urgencias. La pantalla del cliente solo muestra los que todavía están libres.

## Ventanas de cita: cuánto se promete

La **ventana de cita** (*appointment window*) es el intervalo en que el técnico se compromete a llegar. Se promete una ventana y no una hora exacta porque el trabajo de campo tiene incertidumbre: la visita anterior puede alargarse, un conector puede estar sucio, el tránsito cambia. Lo que se elige es su ancho, y cada ancho tiene un costo distinto para cada lado.

- **La mañana o la tarde entera** (de 8 a 12 o de 13 a 17). Para el operador es lo más cómodo: casi cualquier atraso cabe. Para el cliente es lo peor: pierde media jornada esperando.
- **Tres horas** (de 8 a 11, de 11 a 14 o de 14 a 17). Es lo que usa Fibra Ejemplo, y es habitual en el mercado: el cliente organiza su día y al despacho le queda margen.
- **Dos horas o una.** Al cliente le encanta; al operador le cuesta. Con una hora de ventana, un atraso de veinte minutos en la primera visita del día rompe las promesas de las siguientes.

*Diagrama: **Lo que cuesta cada promesa.** Cuatro filas, una por ancho de ventana: mañana o tarde (4 horas), 3 horas, 2 horas y 1 hora. A la izquierda, lo que puede esperar el cliente como máximo. A la derecha, dos barras con el porcentaje de citas en que el técnico llega después de la ventana, para instalaciones de 90 minutos: la gris sin reserva y la azul con una reserva del 15 % del día. Con cuatro horas y reserva se incumple menos del 1 % de las citas; con una hora, el 3,5 % aun con reserva y más del 20 % sin ella. Los números salen del modelo del laboratorio siguiente.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-diagrama-1))

Fíjate en que la ventana angosta no es mala por sí misma. Hay clientes que la pagan, como una pyme que no puede cerrar su local toda la mañana, y operadores que la ofrecen solo para ciertas órdenes. Lo que no funciona es prometer ventanas de una hora con la misma agenda que se armó para ventanas de tres.

## Capacidad por zona, por habilidad y por día

La **capacidad** (*capacity*) es cuánto trabajo se puede hacer. En un FSM se mide en minutos de técnico, y se calcula de arriba abajo:

1. **El turno.** Los técnicos propios de Fibra Ejemplo trabajan de 8:00 a 17:00, nueve horas; las cuadrillas de Cuadrillas del Valle, de 7:00 a 16:00.
2. **Menos el almuerzo.** Una hora. Quedan 480 minutos.
3. **Menos la reserva.** Fibra Ejemplo guarda el 15 % del día para lo que no se puede agendar: reparaciones urgentes, visitas que se alargan. Quedan 408 minutos que sí se ofrecen.
4. **Dividido por lo que dura cada visita más el traslado.** Una instalación toma unos 90 minutos en la casa y 15 de traslado dentro del barrio: 105 minutos. Caben 3,9; es decir, 3 instalaciones por técnico y por día, con algo de holgura.

*Diagrama: **Del turno a los cupos de un técnico.** Una barra que se va achicando de arriba abajo: el turno de 540 minutos; menos 60 de almuerzo, 480; menos el 15 % de reserva, 408. Abajo, dos formas de llenar esos 408 minutos: con instalaciones de 90 minutos más 15 de traslado caben 3 (y sobran 93 minutos); con reparaciones de 45 más 15, caben 6. Las piezas de colores muestran cada visita y su traslado; la gris del final, lo que sobra.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-diagrama-2))

Hasta aquí la cuenta es de un técnico. La agenda la hace por **zona**, por **habilidad** y por **día**, porque cada cliente pide una cita en un lugar, para un tipo de trabajo, en una fecha. En Las Acacias hay dos zonas de despacho, ACA-1 al norte (manzanas 1 a 16) y ACA-2 al sur (17 a 32), y cada técnico tiene las suyas:

| Técnico | Empresa | Habilidades | Zona | Días |
|---|---|---|---|---|
| Jorge | Fibra Ejemplo | instalación, reparación, factibilidad | ACA-1 | lunes a viernes |
| Marta | Fibra Ejemplo | instalación, reparación | ACA-2 | lunes a viernes |
| Raúl | Fibra Ejemplo | reparación, retiro | las dos | lunes a viernes |
| Camila | Fibra Ejemplo | instalación, reparación, retiro | ACA-1 | martes a sábado |
| Ernesto | Fibra Ejemplo | reparación, planta externa | las dos | lunes a viernes |
| Lorena | Fibra Ejemplo | instalación, factibilidad | ACA-2 | martes a sábado |
| Hugo | Cuadrillas del Valle | instalación, reparación, retiro | ACA-2 | lunes a sábado |
| Ramón | Cuadrillas del Valle | instalación, planta externa | las dos | lunes a sábado |

Con esta tabla se entiende el lunes vacío de la vecina de la manzana 4. Para instalar en ACA-1 un lunes solo están Jorge y Ramón, y Ramón reparte su día entre las dos zonas. Son unos 600 minutos ofrecibles: seis instalaciones. El martes llega Camila y la capacidad casi se duplica.

Dos detalles de la cuenta que se olvidan seguido. El primero: **los cupos de dos habilidades no se suman.** Jorge puede instalar o reparar, pero sus 408 minutos son los mismos: si se llenan de instalaciones, ya no le quedan reparaciones. El segundo: **un técnico en dos zonas no está entero en ninguna.** Si Ramón figura con 408 minutos en ACA-1 y otros 408 en ACA-2, la agenda vende el doble de lo que existe.

Mueve los números y mira qué pasa.

> **Laboratorio interactivo: Llena la agenda**
>
> Mueve el número de técnicos de instalación, la duración de cada instalación, el ancho de la ventana y la reserva para urgencias. Mira cuántos cupos se ofrecen en cada franja de un día en Las Acacias, cuántas citas se incumplirían en promedio y cuántas reparaciones urgentes caben en la reserva sin mover a nadie.
>
> Turno de 8:00 a 17:00 con una hora de almuerzo (480 minutos), 15 minutos de traslado entre casas y reparaciones urgentes de 45 minutos más 15 de traslado. Las citas incumplidas salen de simular 3.000 días: cada instalación dura más o menos que el promedio (unos 35 minutos de variación), los traslados también varían y cada técnico recibe en promedio 0,6 urgencias por día que tiene que meter entre dos visitas. La ventana se promete alrededor de la hora en que la agenda planifica llegar; el técnico puede llegar antes dentro de la ventana, nunca antes de que empiece. Es un modelo para comparar, no un pronóstico.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-lab-1

### Práctica (en la terminal): Calcula los cupos de una semana

El código de ejemplo del curso trae un programa que hace la cuenta de esta sección para una semana entera de Las Acacias: lee los turnos y las habilidades de `datos/tecnicos.csv`, la duración media de cada tipo de orden y las órdenes ya pedidas, y te dice qué combinación de zona, habilidad y día se queda sin cupos primero. Hazlo en la carpeta `fsm-ejemplo` del capítulo 2, con el entorno virtual activado.

```
python -m cap04.cupos
python -m cap04.cupos --reserva 0.30
python -m cap04.cupos --crecimiento 2
```

1. Con el primer comando, mira la tabla de cupos libres: una fila por zona y habilidad, una columna por día de la semana del 16 de noviembre.
2. Busca los ceros que no son por falta de demanda sino de técnicos: la factibilidad en ACA-2 el lunes y en ACA-1 el sábado. Compara con la tabla de técnicos de esta sección.
3. Lee el final: qué combinaciones están más cerca de agotarse y con cuánta más demanda se agotarían.
4. El segundo comando sube la reserva al 30 %. Mira cuántos cupos se pierden en la instalación de ACA-1.
5. El tercero simula que la demanda se duplica, como después de una campaña de ventas. Mira qué se agota primero.

**Qué observar:** la instalación en ACA-1 es la primera en apretarse, y casi siempre el lunes: es la zona con menos instaladores y el día en que Camila no trabaja. No es un problema de demanda sino de turnos, y se arregla moviendo un turno, no contratando a nadie. Los ceros de la factibilidad son del mismo tipo: Jorge no trabaja los sábados y Lorena no trabaja los lunes, así que esas franjas no deben aparecer nunca en la página. Si regeneraste los datos con otra semilla, los números cambian, pero el patrón de turnos se mantiene.

## Cupos y reservas para urgencias y para clientes empresa

Si la agenda vendiera el cien por ciento de las horas, cualquier imprevisto rompería el día. Por eso todo FSM guarda una parte de la capacidad fuera de la venta. Hay dos clases de reserva, y conviene no confundirlas.

**La reserva para urgencias** es tiempo que no se le ofrece a nadie por adelantado. Sirve para la reparación que entra a media mañana con prioridad alta, para la avería masiva que necesita una cuadrilla o para la instalación que se alarga porque la caja estaba más lejos. En Fibra Ejemplo es el 15 % del día de cada técnico. Si a las 17 horas no se usó, no se pierde del todo: el despacho la llena durante el día con órdenes sin cita, como el mantenimiento preventivo o un retiro con ventana ancha.

**El cupo reservado para clientes empresa** es tiempo que sí se ofrece, pero solo a algunos. La Farmacia Las Acacias tiene un contrato que promete reparación en ocho horas, y el Colegio Los Álamos, en cuatro. Si esas promesas tuvieran que competir con las citas de los hogares, se romperían el día en que la agenda está llena. Por eso se guarda, por zona y por día, un cupo que solo pueden tomar las órdenes con ese nivel de servicio.

La reserva tiene un costo visible: son horas pagadas que la página no vende. Y tiene un beneficio que se ve menos: es el colchón que hace que las citas se cumplan. Una agenda sin reserva parece más eficiente en la planilla y es la que más promesas rompe, como mostró el laboratorio. El tamaño correcto de la reserva no se adivina: se calcula con cuántas órdenes urgentes entraron en las mismas semanas del año anterior, y se revisa cada mes.

## Autoagendamiento: el cliente elige su cita

El **autoagendamiento** (*self-scheduling*) es que el cliente elija su cita sin hablar con nadie: en la página web, en la app o en una conversación de WhatsApp. El canal es del CRM, que es el dueño de la conversación con el cliente (el curso [Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html) lo trata a fondo). La agenda es del FSM. Entre los dos hay un diálogo de dos pasos que la industria tiene estandarizado.

*Diagrama: **Una cita elegida por el cliente, paso a paso.** Cuatro participantes: el cliente, el canal (web o WhatsApp, del CRM), el FSM y el despacho. En la búsqueda (① a ③), el cliente pide una cita, el canal le pregunta al FSM qué franjas hay para su dirección, su tipo de orden y la semana, y el FSM responde solo con las que tienen cupo para esa zona y esa habilidad. En la reserva (④ a ⑥), el cliente elige el martes de 14 a 17, el canal la reserva y el FSM la confirma y descuenta el cupo. En la confirmación (⑦), el CRM le manda el mensaje al cliente. Más tarde (⑧), el despacho asigna la orden a un técnico concreto. A la derecha, las fases: buscar y reservar son dos pedidos distintos, y entre uno y otro alguien más puede tomar el cupo.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-diagrama-3))

El contrato que describe ese diálogo es la **TMF646** del TM Forum (*Appointment Management*, gestión de citas), que el curso [OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) usa en su práctica: una operación para buscar franjas (`searchTimeSlot`) y otra para reservar una (`appointment`). Que sean dos pasos tiene una consecuencia que todo agente conoce: la franja que el cliente vio libre puede no estarlo cuando la elige, porque otro cliente la tomó en el medio. Un buen FSM lo resuelve reservando la franja por unos minutos mientras el cliente decide, o avisando con claridad que ya no está y ofreciendo la siguiente.

Lo que el cliente nunca ve es la cuenta de la sección anterior. Ve que algunas franjas aparecen y otras no, y no sabe que una franja puede faltar por tres razones distintas: porque está llena, porque nadie con esa habilidad trabaja ese día en su zona o porque lo que queda es la reserva para urgencias. Pruébalo como cliente.

> **Laboratorio interactivo: Autoagendamiento**
>
> Eres un cliente de Las Acacias que pide una cita para la semana del 16 de noviembre. Elige tu zona y el tipo de trabajo, y mira qué franjas te ofrece el FSM. Toca una franja vacía para ver por qué desapareció, y una libre para reservarla y ver cómo baja el cupo. Cambia de tipo de trabajo o de zona y mira qué días aparecen y desaparecen.
>
> Los turnos, las zonas y las habilidades son los de los ocho técnicos de Las Acacias en `datos/tecnicos.csv`. Cada visita ocupa su duración media más 15 minutos de traslado: instalación 90, reparación 45, retiro 20 y factibilidad 30. Cada franja guarda el 15 % de su tiempo como reserva para urgencias. Quien cubre las dos zonas reparte su tiempo por mitades. Lo ya vendido de la semana es inventado para el laboratorio.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-lab-2

## Reprogramaciones, confirmación el día antes y citas fallidas

Una cita agendada no es una cita cumplida. Entre el día en que se agenda y el día de la visita pasan cosas: el cliente tiene un imprevisto, se olvida, se va de viaje. Cada una de esas cosas termina en uno de dos lugares. Si el cliente avisa antes, es una **reprogramación** (*rescheduling*): la orden vuelve a «agendada» con una cita nueva, y el cupo viejo queda libre para otro. Si no avisa, el técnico va y la visita termina en «fallida», con el motivo «cliente ausente», como la de la casa 234 del capítulo 3.

La diferencia de costo es enorme. Una reprogramación con un día de aviso no cuesta casi nada: el cupo se vuelve a ofrecer. Una visita fallida cuesta el traslado, el tiempo de espera en la puerta, el cupo que no se pudo usar y una segunda visita.

Por eso casi todos los operadores hacen una **confirmación el día antes** (*appointment confirmation*). La tarde anterior, el FSM le pide al CRM que le mande al cliente un mensaje: «Mañana entre 8 y 11 lo visita un técnico de Fibra Ejemplo. Responda 1 para confirmar o 2 para cambiar la cita». Los que responden 2 se reprograman en el momento. Los que no responden quedan marcados, y el despacho puede llamarlos por la mañana o ponerlos al final de la ruta. Y si hay clientes esperando un cupo, los que se liberan se les ofrecen: una **lista de espera** (*waitlist*) convierte las ausencias anunciadas en visitas.

*Diagrama: **La confirmación del día antes y la cita fallida.** Cinco participantes: el FSM, el CRM, el cliente, el técnico y el despacho; el tiempo corre hacia abajo. La víspera (① a ③), a las 18:00, el FSM pide el recordatorio, el CRM se lo manda al cliente y el cliente responde: si cambia la cita, el cupo vuelve a la agenda. El día de la visita (④ a ⑦), si el cliente no respondió y no está, el técnico llega, toca el timbre, espera diez minutos y llama; la app guarda la hora, la ubicación y una foto de la puerta, y la orden pasa a «fallida» con el motivo «cliente ausente». Después (⑧ y ⑨), el FSM avisa al CRM, que le ofrece al cliente otra cita, y el despacho rellena el hueco de la ruta con una orden sin cita. A la derecha, el costo de cada camino: casi nada si el cliente avisa la víspera, una visita entera si no.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-diagrama-4))

## «Cliente ausente»: cómo se prueba, qué se cobra y cómo se reagenda

El motivo «cliente ausente» es delicado, porque el cliente casi siempre dice que estuvo. «Nadie tocó el timbre», «estuve toda la mañana». Si el operador no puede probar que el técnico fue, la conversación termina en un reclamo, y a veces en un crédito para el cliente. Por eso la app no deja marcar «cliente ausente» con un botón y nada más. Pide tres pruebas:

- **La ubicación y la hora**, que el teléfono guarda al marcar «en sitio» y al marcar «fallida». Dicen que el técnico estuvo en la puerta, a qué hora y cuánto tiempo.
- **Una llamada al cliente** desde la app, que queda registrada con su hora y su duración, aunque nadie conteste.
- **Una foto de la puerta** o de la fachada, con la hora y la ubicación en sus datos.

Además, el técnico tiene que esperar un tiempo mínimo, que fija el operador. En Fibra Ejemplo son diez minutos. Así se evita la visita de treinta segundos que llega, toca una vez y se va. El capítulo 7 muestra cómo la app guarda todo eso aunque no haya señal.

**¿Se cobra?** Depende del operador y de lo que permita la regulación de cada país. Algunos cobran la segunda visita de una instalación cuando la primera falló por ausencia; otros no cobran nada y prefieren no pelear con un cliente nuevo. Lo que todos hacen es registrarlo: dos ausencias seguidas, en Fibra Ejemplo, cancelan la orden y la devuelven al CRM, que decide si vale la pena volver a contactar al cliente.

**¿Cómo se reagenda?** Con prioridad, pero sin saltarse a nadie: la nueva cita se ofrece en las primeras franjas libres, y el CRM se la propone al cliente en el mismo mensaje que le avisa que el técnico fue. En la casa 234, la visita fallida fue a las 8:31 y la nueva cita estaba agendada a las 9:32.

Simula una semana de Las Acacias y mira cuánto cuestan las ausencias, con y sin confirmación.

> **Laboratorio interactivo: Cliente ausente**
>
> Una semana de visitas en Las Acacias. Mueve la tasa de ausencia, activa o no la confirmación el día antes y la lista de espera, y ajusta el costo de una hora de técnico con su camioneta. Mira, día por día, cuántas visitas se completan, cuántas fallan por ausencia y cuántas se liberan a tiempo, y cuánto cuestan las fallidas en la semana y en el año.
>
> Una semana de lunes a sábado con 30 visitas por día en Las Acacias. Con la confirmación, 6 de cada 10 clientes que no van a estar lo avisan la víspera. Con la lista de espera, 8 de cada 10 cupos liberados se le ofrecen a otro cliente y se usan. Una visita fallida cuesta el traslado y los diez minutos de espera en la puerta (25 minutos de técnico) más el cupo perdido: la hora y media de trabajo que ya no se puede vender, menos lo que el despacho rellena con trabajo sin cita (la mitad). Un cupo liberado a tiempo sin lista de espera pierde solo esa mitad. Los costos son de ejemplo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html#04-lab-3

## Pronosticar la demanda para planificar técnicos

Todo lo anterior supone que la cantidad de técnicos ya está decidida. Pero alguien tiene que decidirla, y con semanas o meses de anticipación, porque un técnico nuevo no se contrata ni se capacita de un día para otro. Para eso se hace un **pronóstico de demanda** (*demand forecast*): cuántas órdenes de cada tipo van a llegar por zona y por semana.

La demanda de campo tiene patrones que se repiten y que se pueden aprovechar:

- **Las instalaciones siguen a las ventas**, y las ventas siguen a las campañas comerciales. Si el área comercial planea una promoción en noviembre, la agenda de instalación de diciembre tiene que saberlo antes.
- **Las reparaciones siguen al clima y al calendario.** Las lluvias traen humedad a las cajas y los cortes de luz traen equipos que no vuelven a encender. Los lunes llegan los reclamos acumulados del fin de semana.
- **Los retiros siguen a las bajas**, que se pueden estimar con la tasa de bajas de cada mes.

Con el pronóstico se calcula cuántas horas de técnico hacen falta, y con las horas, cuántos técnicos, en qué zonas y con qué habilidades. Es la misma lógica de la sección de capacidad, al revés: en vez de preguntar cuántas visitas caben con los técnicos que hay, se pregunta cuántos técnicos hacen falta para las visitas que vienen. Los métodos de pronóstico, de los promedios móviles a los modelos que capturan tendencia y estacionalidad, están en el curso [Series de tiempo](https://aaramirez.github.io/mate-series-de-tiempo/temario.html); y la versión de este problema para los agentes de un centro de llamadas, con turnos y reductores, está en [Cómo funciona un call center](https://aaramirez.github.io/call-center/temario.html).

> **Un caso real.** Un operador FTTH de la región ofrecía en su página todas las franjas de la semana como si la capacidad fuera la misma todos los días. Los lunes, cuando llegaban los reclamos del fin de semana, las reparaciones urgentes desplazaban a las instalaciones agendadas, y los clientes nuevos recibían una llamada para mover su cita el mismo día. Al calcular los cupos por zona, por habilidad y por día con los turnos reales, y al guardar los lunes una reserva más grande para reparaciones, la página dejó de mostrar franjas que no se podían cumplir. Se vendieron menos citas los lunes y más los martes, y las reprogramaciones forzadas por el operador casi desaparecieron.

> **En la práctica.** Si trabajas en ventas o en atención, la próxima vez que una franja no aparezca, recuerda las tres razones: está llena, nadie con esa habilidad trabaja ese día en esa zona o es la reserva. Ofrecer «por favor, déjenme meterla igual» es pedirle al sistema que rompa una promesa. Si trabajas en despacho, mira cada mañana las citas sin confirmar: son las que tienen más probabilidad de terminar en «cliente ausente», y conviene llamarlas antes de que salga la camioneta. Y si trabajas en finanzas o en planificación, la reserva no es tiempo perdido: es lo que hace que las citas se cumplan, y su tamaño se discute con datos de urgencias, no con la planilla.

La idea con la que cierra este capítulo es la del consultorio: **la agenda ofrece solo los turnos que los médicos pueden atender, y guarda siempre un hueco para el que llega sin turno.**

### Pruébate

- **¿De qué tres cosas salen los cupos que el FSM le ofrece a un cliente?**
  Respuesta: De los turnos de los técnicos de esa zona con esa habilidad, de lo que dura cada tipo de orden (más el traslado) y de cuánto se guarda como reserva para urgencias.
- **Un técnico trabaja de 8 a 17 con una hora de almuerzo y una reserva del 15 %. ¿Cuántas reparaciones de 45 minutos más 15 de traslado puede tener agendadas?**
  Respuesta: 540 − 60 = 480 minutos; menos el 15 %, 408. Divididos por 60, son 6,8: seis reparaciones.
- **¿Por qué no se pueden sumar los cupos de instalación y de reparación de un mismo técnico?**
  Respuesta: Porque salen de los mismos minutos: si Jorge llena su día de instalaciones, ya no le queda tiempo para reparaciones.
- **¿Por qué el lunes no hay franjas de instalación en ACA-1 aunque el martes haya muchas?**
  Respuesta: Porque el lunes solo instalan ahí Jorge y la mitad del día de Ramón; Camila trabaja de martes a sábado. La capacidad del lunes es casi la mitad.
- **¿Qué diferencia hay entre una reprogramación y una visita fallida por cliente ausente, y cuál cuesta más?**
  Respuesta: En la reprogramación el cliente avisa antes y el cupo se vuelve a ofrecer. En la fallida el técnico va y no hay nadie: se pierden el traslado, la espera y el cupo, y hace falta otra visita. Cuesta mucho más la fallida.
- **¿Qué pruebas guarda la app antes de dejar marcar «cliente ausente»?**
  Respuesta: La hora y la ubicación al llegar y al marcar la falla, una llamada al cliente registrada y una foto de la puerta, además de un tiempo mínimo de espera.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la ley de Little y qué relación hay entre la cantidad de órdenes que esperan, las que llegan por día y el tiempo de espera?
   Pista: busca «ley de Little L = λW».
2. ¿Qué es el *overbooking* de las aerolíneas y por qué podría o no podría usarse en una agenda de técnicos?
   Pista: busca «overbooking gestión de ingresos aerolíneas».
3. ¿Qué es la distribución normal y por qué los atrasos que se acumulan a lo largo del día se parecen a ella?
   Pista: busca «teorema central del límite suma de tiempos».
4. ¿Qué dice la regulación de protección al consumidor de tu país sobre las visitas técnicas incumplidas por el operador?
   Pista: busca el reglamento de servicios de telecomunicaciones de tu regulador.
5. ¿Cómo funcionan los mensajes con botones de WhatsApp que usan las empresas para confirmar citas, y qué es una plantilla aprobada?
   Pista: busca «WhatsApp Business plantillas de mensajes».

### Para saber más

- [TMF646 Appointment Management: especificación en GitHub (TM Forum, inglés)](https://github.com/tmforum-apis/TMF646_AppointmentManagement) · norma
- [La fuerza de trabajo en campo, capítulo 9 del curso OSS: agendamiento y ventanas](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Previsión de la demanda (Wikipedia)](https://es.wikipedia.org/wiki/Previsi%C3%B3n_de_la_demanda) · lectura
- [Disponibilidad y calendario en el FSM de la OCA para Odoo (GitHub, inglés)](https://github.com/OCA/field-service/tree/18.0/fieldservice_availability) · código

Lo que te llevas: **una cita es una promesa: se ofrece solo la capacidad que existe, y se guarda un margen para lo que no se puede agendar.**

---

# Asignación y despacho: la persona correcta para cada orden

*Treinta órdenes, ocho técnicos y una mañana que nunca sale como se planeó. Este capítulo muestra cómo decide un FSM quién hace cada orden: primero quién puede, después quién conviene, y qué pasa cuando a las once entra una urgencia que desarma el plan.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html.

Es el martes 10 de noviembre, a las 7:15, en la central Norte de Fibra Ejemplo. Ismael, el despachador, tiene en la pantalla las treinta órdenes del día en Las Acacias: veinte instalaciones, ocho reparaciones y dos retiros, todas con su cita ya agendada ([capítulo 4](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)). Tiene también a ocho personas para hacerlas: seis técnicos propios (Jorge, Marta, Raúl, Camila, Ernesto y Lorena) y las dos cuadrillas de Cuadrillas del Valle, la empresa contratista, que hoy salen con Hugo y con Ramón.

La agenda prometió las citas. Ahora hay que decidir **quién** va a cada una. No es una decisión trivial: Raúl no instala, Ernesto es el único con equipo de empalme, Lorena y Marta trabajan en la zona sur, y las cuadrillas contratistas cobran por orden. Si Ismael se equivoca, una cita se cae porque el técnico no sabe hacer el trabajo, o porque está en la otra punta del barrio, o porque le tocaron tres instalaciones en la misma franja. Y a las once, cuando el plan esté en marcha, va a entrar una urgencia que lo desarma.

Este capítulo cuenta cómo un FSM ayuda a tomar esa decisión: las reglas, la diferencia entre técnicos propios y contratistas, cuánto decide la máquina y cuánto el despachador, cómo se rehace el plan durante el día, cómo se ve la consola de Ismael y por qué repartir bien no es lo mismo que repartir rápido. El orden en que cada técnico visita sus casas es tema del [capítulo 6](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html).

## El jefe de cocina

> **Imagínalo así.** Piensa en la cocina de un restaurante a la hora del almuerzo. Las comandas llegan una tras otra y el jefe de cocina las reparte. No le da el pescado al pastelero, aunque esté libre: se lo da a quien sabe hacerlo. Entre los que saben, elige al que tiene el fogón desocupado, no al que ya tiene cuatro platos en marcha. La mesa del cumpleaños, que pidió hace cuarenta minutos, pasa antes que la que acaba de sentarse. Y si un cliente habitual siempre pide que su carne la haga el mismo cocinero, el jefe lo tiene en cuenta. Cuando a mitad del servicio se quema una olla, el jefe no tira el plan entero: mueve dos o tres comandas y sigue.

En un operador, las comandas son las **órdenes de trabajo** (*work orders*), los cocineros son los técnicos y el jefe de cocina es el **despachador** (*dispatcher*), con el FSM como ayudante. La acción de repartir se llama **asignación** (*assignment*): decidir qué técnico hace cada orden. Y el **despacho** (*dispatch*) es la asignación más todo lo que viene después durante el día: mandarle la orden al técnico, seguirla y rehacer el plan cuando algo cambia. En el [capítulo 3](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html) esto se ve como un cambio de estado: la orden pasa de «agendada» a «asignada» cuando tiene técnico.

## Reglas de asignación: quién puede y quién conviene

Toda asignación, manual o automática, sigue el mismo razonamiento en dos pasos. **Primero se filtra quién puede** hacer la orden: las reglas duras, las que no se negocian. **Después se elige quién conviene** entre los que quedan: las reglas blandas, las que se ponderan.

*Diagrama: **Cómo se elige al técnico de una orden.** Un embudo de izquierda a derecha para una instalación en la casa 308, zona sur, con cita de 8:00 a 11:00. Empiezan los ocho técnicos del día. El filtro de habilidad deja afuera a Raúl y a Ernesto, que no instalan: quedan seis. El de zona deja afuera a Jorge y a Camila, que cubren la zona norte: quedan cuatro (Marta, Lorena, Hugo y Ramón). El de turno no saca a nadie. El de cupo en la franja deja afuera a Lorena, que ya tiene la franja llena: quedan tres. A la derecha, la elección entre los tres que quedan: menor carga del día y, si empatan, el más cerca de su visita anterior. Gana Marta. Abajo de cada filtro, en gris, la regla que lo define.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-diagrama-1))

### Las reglas duras

- **Habilidad** (*skill*). Cada orden pide una habilidad según su tipo ([capítulo 2](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html)): instalar, reparar, retirar, hacer planta externa. Cada técnico tiene una lista de habilidades certificadas. En Fibra Ejemplo, Raúl solo hace reparaciones y retiros; Ernesto hace reparaciones y planta externa, es decir, empalmes en la calle; Lorena instala y hace visitas de factibilidad, pero no repara. Mandar a alguien a hacer un trabajo que no sabe es la forma más rápida de tener una visita fallida y una reincidencia.
- **Zona** (*territory*). Las Acacias está dividida en dos zonas de despacho: `ACA-1`, las manzanas 1 a 16, al norte, y `ACA-2`, las manzanas 17 a 32, al sur. Jorge y Camila cubren el norte; Marta, Lorena y Hugo, el sur; Raúl, Ernesto y Ramón, las dos. La zona no es un capricho: reduce kilómetros, hace que el técnico conozca las cajas y los vecinos, y le da a cada supervisor un territorio claro.
- **Turno** (*shift*). El técnico tiene que trabajar ese día. Camila y Lorena trabajan de martes a sábado, y las cuadrillas contratistas empiezan y terminan una hora antes que los propios.
- **Capacidad** (*capacity*). Al técnico le tiene que caber la orden: en la franja de la cita (tres horas, de las que el código de ejemplo usa 210 minutos contando los traslados) y en el día (ocho horas).

### Las reglas blandas

Entre los que pueden, ¿quién conviene? Aquí entran criterios que se ponderan unos contra otros:

- **Carga del día.** Preferir al que tiene menos trabajo asignado, para repartir parejo y dejar margen a todos.
- **Cercanía.** Preferir al que va a estar más cerca, porque cada minuto de manejo es un minuto sin trabajar. La cercanía exacta depende de la ruta ([capítulo 6](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html)); para asignar basta con estimarla desde la visita anterior.
- **Prioridad.** Las órdenes más urgentes se reparten primero, para que elijan técnico antes de que se llenen los cupos. Una reparación de un cliente empresa con contrato de cuatro horas va antes que una instalación normal, y un retiro, al final.
- **Continuidad** (*continuity*). Mandar al mismo técnico que ya estuvo en esa casa. Conoce la instalación, el cliente lo conoce a él y la visita es más corta. Pero tiene una contracara: si la orden es una reincidencia, mandar al mismo que dejó el problema puede repetirlo, y muchos operadores prefieren justo lo contrario, otro técnico que revise con ojos nuevos ([capítulo 13](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html)).

Las reglas blandas se combinan en un **puntaje** (*score*): cada criterio suma o resta puntos, con un peso que el operador decide, y gana el técnico con mejor puntaje. Cambiar los pesos cambia el carácter del despacho: con mucho peso en la cercanía, los técnicos manejan poco pero algunos terminan sobrecargados; con mucho peso en la carga, se reparte parejo pero se maneja más.

### Práctica (en la terminal): Un asignador por reglas contra el despachador

Vas a usar el código de ejemplo del curso, `fsm-ejemplo`, para correr un asignador por reglas sobre las treinta órdenes del martes 10 de noviembre y compararlo con la asignación manual que hizo el despachador ese día. Necesitas Python 3.11 o más nuevo. Descarga el código de [fsm-ejemplo.zip](https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip), descomprímelo y abre una terminal en la carpeta `fsm-ejemplo`. Si ya preparaste el entorno en un capítulo anterior, empieza por el paso que lo activa.

```
# Windows
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap05.asignador
python -m cap05.asignador --dia 2026-11-17

# macOS y Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap05.asignador
python -m cap05.asignador --dia 2026-11-17
```

1. Lee `cap05/asignador.py`: aplica los filtros en orden (habilidad, zona, turno, cupo en la franja y carga del día) y, entre los que quedan, elige al de menor carga y, si empatan, al más cercano. Las órdenes se reparten por prioridad y después por hora de la cita.
2. Mira la tabla: para cada técnico, cuántas órdenes y minutos le dio el despachador y cuántos le da el asignador, y qué reglas rompió la asignación manual.
3. Mira la lista final: las órdenes que el asignador no pudo asignar y la regla que las dejó afuera.
4. Córrelo con otro día y compara.

**Qué observar:** el asignador cambia de técnico a más de la mitad de las órdenes, y la asignación manual rompe alguna regla que el programa nunca rompería: una orden fuera de la zona del técnico y una franja con más trabajo del que cabe. Pero el asignador deja dos instalaciones de la zona sur sin técnico, porque a las 8:00 ya no queda nadie con cupo en esa franja: el despachador las resolvió estirando la franja de alguien, algo que una regla estricta no se permite. Fíjate también en Ernesto: el asignador le da casi nada, porque solo puede reparar, y a él hay que guardarlo para lo que solo él sabe hacer.

## Cuadrillas propias y contratistas

Casi ningún operador hace todo el trabajo de campo con técnicos propios. La demanda sube y baja (una campaña comercial, una tormenta, el lanzamiento de un barrio nuevo), y tener personal propio para el pico significa tenerlo parado en el valle. La salida habitual es una mezcla: un núcleo de técnicos propios y una o varias empresas **contratistas** (*contractors*) que absorben el resto. En Las Acacias, Fibra Ejemplo trabaja con Cuadrillas del Valle, que tiene dos cuadrillas en el barrio.

Para el FSM, un contratista es un técnico más con cuatro diferencias que cambian la asignación:

- **Cupos** (*quotas*). El contrato suele garantizarle al contratista un mínimo de órdenes por día o por semana, y fijar un máximo. Si el despachador le da menos del mínimo, el operador paga igual; si le da más del máximo, el contratista no responde por la calidad. El asignador tiene que respetar ese piso y ese techo.
- **Tarifas** (*rates*). El técnico propio cuesta lo mismo haga tres órdenes o cinco; el contratista cobra **por orden cerrada**, según una tabla de precios por tipo de trabajo que en el sector se llama **baremo**. Por eso, en un día flojo conviene llenar primero a los propios, y en un día cargado, a los contratistas. La liquidación de lo que se le paga es del curso [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html).
- **Zonas y habilidades por contrato.** Lo que el contratista puede hacer y dónde lo dice el contrato, no su currículum. Hugo, de Cuadrillas del Valle, instala, repara y retira en la zona sur; Ramón instala y hace planta externa en las dos zonas.
- **Lo que ve del sistema.** El contratista no entra al FSM como un empleado.

*Diagrama: **La misma orden, vista por el despachador y por el contratista.** Dos tarjetas de la misma instalación, una al lado de la otra. A la izquierda, la del despachador de Fibra Ejemplo: cliente, teléfono, dirección, plan y precio, historia de pagos, historia de visitas con sus técnicos, puerto y caja NAP, seriales, notas internas y el costo de la orden. A la derecha, la del portal del contratista: solo cliente, teléfono, dirección, ventana, caja NAP y puerto, materiales y el checklist. En gris, tachados, los campos que el contratista no ve: el plan y el precio, la historia de pagos, las notas internas y los técnicos de otras empresas. Abajo, una línea: el contratista ve lo que el trabajo necesita, y sus técnicos usan la misma app que los propios.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-diagrama-2))

El contratista entra por un **portal de contratista** (*contractor portal*): una vista del FSM filtrada que le muestra solo las órdenes que le asignaron, con los datos justos para hacerlas. Sus técnicos usan la misma app que los propios ([capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)), con el mismo checklist y las mismas evidencias obligatorias: si no fuera así, la calidad del trabajo contratado sería invisible. Lo que el contratista no ve es lo que no necesita: el plan y el precio del cliente, su historia de pagos, las órdenes de otros contratistas. Es una regla de protección de datos y también una de negocio: un contratista que ve todas las órdenes del barrio puede llevarse clientes. Cómo se mide la calidad de cada contratista y qué se hace cuando falla es tema del [capítulo 14](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html).

## Asignación manual, asistida y automática

¿Quién aprieta el botón? Hay tres niveles, y casi todos los operadores pasan por los tres, en ese orden, a medida que confían en sus datos:

- **Manual.** El despachador asigna cada orden arrastrándola a un técnico en la pantalla. El FSM solo muestra la información: el mapa, la carga de cada uno, sus habilidades. Funciona con pocos técnicos y un despachador con experiencia, que conoce a cada persona mejor que cualquier regla. Su límite es la escala y la memoria: con treinta órdenes y ocho técnicos, alguien termina fuera de zona o con una franja imposible, como vimos en la práctica.
- **Asistida.** El FSM propone un técnico para cada orden, con su puntaje y la razón («Marta: tiene la habilidad, está en zona, le quedan 90 minutos en la franja»), y el despachador acepta, cambia o rechaza. Es el punto de equilibrio de muchos operadores: la máquina hace la cuenta, la persona pone el criterio.
- **Automática.** El FSM asigna solo, por reglas o con un optimizador, y el despachador interviene únicamente en las excepciones: las órdenes que no tienen candidato, las urgencias, los conflictos. Es la más rápida y la que mejor escala, y la más peligrosa si los datos están mal: un técnico con una habilidad mal cargada recibe órdenes que no sabe hacer, todo el día, sin que nadie lo note.

La máquina es mejor en lo que es cuenta: respetar todas las reglas duras a la vez, no olvidar ninguna orden, repartir parejo y recalcular en segundos. La persona es mejor en lo que no está en los datos: que Hugo tuvo un problema con ese cliente el mes pasado, que la calle de la casa 460 está cortada por una obra, que Camila está aprendiendo y conviene darle una instalación sencilla. Por eso incluso el despacho automático más avanzado deja al despachador la última palabra en las excepciones.

Cuando la asignación automática no es por reglas sino con un optimizador, el problema tiene nombre en la matemática: es un **problema de asignación** (*assignment problem*), emparejar trabajos con personas al menor costo total, y se resuelve con métodos clásicos como el método húngaro. En la práctica, los FSM lo resuelven junto con las rutas, porque el costo de darle una orden a un técnico depende de dónde estarán sus otras visitas ([capítulo 6](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html)). La teoría está en el curso [Investigación de operaciones](https://aaramirez.github.io/investigacion-de-operaciones/temario.html).

Prueba tú a hacer de Ismael.

> **Laboratorio interactivo: Despachador**
>
> Asigna las treinta órdenes del martes en Las Acacias a los seis técnicos propios y a las dos cuadrillas contratistas, con el selector de cada orden. Mira cuántas citas se cumplen, cuántas horas extra aparecen, cuántos kilómetros se manejan y qué reglas se rompen. Compara tu asignación con la del despachador y con la del asignador por reglas.
>
> Datos del martes 10 de noviembre del código de ejemplo. Duraciones: instalación 90 min, reparación 45, retiro 20. Cada técnico sale de la central Norte al empezar su turno (propios 8:00 a 17:00, contratistas 7:00 a 16:00), hace sus órdenes en el orden de sus citas y vuelve; 20 km/h y 3 minutos para estacionar. Una cita se cumple si llega antes de que termine su ventana de 3 horas. Baremo de ejemplo de Cuadrillas del Valle: instalación US$ 35, reparación US$ 25, retiro US$ 12.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-lab-1

## Despacho dinámico: cuando el día cambia

El plan de las 7:15 es el mejor que se pudo hacer con lo que se sabía a las 7:15. Antes del mediodía ya cambió. Las tres cosas que pasan casi todos los días son estas:

**Entra una urgencia.** A las 11:00, el Colegio Los Álamos, un cliente empresa en la zona sur de Las Acacias con un contrato de reparación en cuatro horas, se queda sin servicio. El ticket técnico lo abre el sistema de tickets a partir de una alarma del **NMS** (*Network Management System*, sistema de gestión de red) o de la llamada del colegio ([curso NMS](https://aaramirez.github.io/nms/temario.html)), y le pide una orden de trabajo al FSM. Hay que tener a alguien en el colegio antes de las 15:00. Pero todos los técnicos con la habilidad están ocupados con citas de clientes que también esperan.

**Un técnico se retrasa.** Jorge se demoró 40 minutos en una instalación porque la acometida tuvo que pasar por un techo. Su siguiente cita vence a las 11:00 y no va a llegar. ¿Se espera, se le pasa la cita a otro, o se llama al cliente para correrla?

**Una orden se cae.** El cliente de las 14:00 de Marta llamó para cancelar, o Marta llegó y no había nadie ([capítulo 4](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)). Queda un hueco de hora y media que conviene llenar con algo útil: adelantar una orden de mañana o tomar una urgencia.

*Diagrama: **La urgencia de las 11:00, de la alarma a la puerta del colegio.** Cinco participantes: el sistema de tickets, el FSM, Ismael en su consola, la app de Hugo y el CRM. ① El sistema de tickets pide una orden de reparación para el Colegio Los Álamos, prioridad urgente, con vencimiento a las 15:00. ② El FSM busca los técnicos que pueden y calcula, para cada uno, el costo de meter la urgencia en su día: qué citas se correrían y cuáles se caerían. ③ Le propone a Ismael las tres mejores opciones. ④ Ismael elige a Hugo, que está en la zona sur. ⑤ El FSM inserta la orden en la ruta de Hugo, después de la visita en curso, y ⑥ la manda a su app. ⑦ El FSM avisa al CRM las horas nuevas de las dos citas de Hugo que se corren, y ⑧ el CRM avisa a esos clientes. A la derecha, las fases: pedir, decidir, insertar y avisar.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-diagrama-3))

En los tres casos el despachador hace lo mismo que el jefe de cocina con la olla quemada: **no tira el plan, lo remienda.** La herramienta es la **inserción** (*insertion*) del capítulo 6: para cada técnico posible, el FSM calcula qué pasa si mete la urgencia en su día, en el mejor lugar de su ruta. Mira cuánto se corren las visitas siguientes y, sobre todo, cuáles se salen de su ventana. A eso se le llama **efecto en cadena** (*knock-on effect*): mover una orden empuja a la siguiente, que empuja a la siguiente, hasta que una se cae.

Tres reglas sensatas evitan que el remiendo empeore las cosas:

- **No mover lo que ya está en marcha.** La visita en curso y la siguiente, si el técnico ya va en camino, no se tocan. Cambiarle la ruta a alguien que está estacionando frente a una casa solo genera confusión.
- **Preferir el hueco al empujón.** Si alguien tiene un hueco (una orden que se cayó, un técnico que terminó temprano), se usa primero. Empujar las citas de otro es el último recurso.
- **Avisar al cliente que se corre, antes de que llame.** Si una cita se va a correr más de quince minutos o se va a caer, el cliente tiene que enterarse por el operador, no por la espera ([capítulo 16](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html)).

> **Laboratorio interactivo: Entra una urgencia**
>
> A las 11:00 entra una reparación urgente del Colegio Los Álamos, que vence a las 15:00. Elige a qué técnico se la das y mira qué citas suyas se corren y cuáles se caen en cadena, si llega a tiempo al colegio y si termina con horas extra. Busca la opción que cumple el contrato con menos daño.
>
> El plan de la mañana es la asignación del despachador del martes 10 de noviembre (laboratorio anterior). La urgencia entra a las 11:00: el Colegio Los Álamos, en la manzana 31 de la zona sur, contrato de reparación en 4 horas; la reparación lleva una hora y media, porque hay que cambiar el equipo del colegio. Se inserta después de la visita en curso del técnico; las visitas siguientes se corren. Una cita llega tarde si el técnico llega después del final de su ventana de 3 horas.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-lab-2

## La consola del despachador

Todo lo anterior pasa en una pantalla. La **consola de despacho** (*dispatch console*) es la herramienta de trabajo de Ismael, y en todas las plataformas del mercado tiene las mismas tres piezas.

*Diagrama: **La consola de Ismael a las 11:05.** Tres paneles. Arriba a la izquierda, el mapa de Las Acacias con sus dos zonas, un ícono de camioneta por técnico con su color y las órdenes del día como puntos: grises las pendientes, del color del técnico las asignadas, con un círculo las cerradas, y un rombo rojo la urgencia del Colegio Los Álamos sin asignar. Arriba a la derecha, las alertas: «urgente sin asignar, vence 15:00», «Jorge: la cita de las 11:00 va a llegar tarde» y «el teléfono de Raúl no sincroniza desde las 10:40». Abajo, ocupando todo el ancho, el tablero de Gantt: una fila por técnico, de 7:00 a 17:00, con un bloque por orden en el color de su tipo, el viaje entre bloques en gris, una línea vertical en la hora actual y, en la fila de Jorge, un bloque que se pasó de su ventana marcado en rojo.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html#05-diagrama-4))

- **El mapa** muestra dónde está cada técnico, según la última posición que mandó su app, y dónde están las órdenes, con un color por estado. Sirve para las decisiones de cercanía: quién está más cerca de la urgencia.
- **El tablero de Gantt** (*Gantt chart*), llamado así por el ingeniero que lo popularizó hace más de un siglo, muestra el día como barras sobre una línea de tiempo: una fila por técnico, un bloque por orden. Es la vista de la carga: quién está lleno, quién tiene un hueco, qué bloque se va a salir de su ventana. En muchas consolas, asignar o mover una orden es arrastrar su bloque de una fila a otra.
- **Las alertas** son la lista de lo que necesita atención ahora. Una buena consola no avisa de todo: avisa de lo que va a salir mal si nadie hace nada. La más útil es la **alerta de atraso** (*late alert*): la hora estimada de llegada del técnico a su siguiente cita ya pasa el final de la ventana. Llega antes del incumplimiento, cuando todavía se puede reasignar o avisar al cliente.

Una alerta más, que se olvida a menudo: **la hora de la última sincronización** de cada teléfono. Si la app de un técnico no habla con el servidor desde hace veinte minutos (un sótano, una zona sin cobertura), su posición y sus estados en la consola son viejos, y una urgencia que se le asigne no la va a ver hasta que vuelva la señal ([capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)). Ismael no debería contar con él sin llamarlo.

Las plataformas comerciales llaman a esta pantalla de distintas formas (la *Dispatcher Console* de Salesforce Field Service, el *Schedule Board* de Dynamics 365 Field Service, la consola de despacho de Oracle Field Service), pero las tres piezas son las mismas. En las abiertas, Odoo Field Service ofrece una vista de mapa y otra de Gantt, y ERPNext una agenda por técnico.

## Equidad y carga

Queda una pregunta que los algoritmos no se hacen solos: ¿es justo el reparto?

En todo equipo hay un técnico mejor que los demás. Resuelve más rápido, no reincide, los clientes lo felicitan. La tentación, para el despachador y para el algoritmo, es darle a él todo lo difícil: las reparaciones raras, los clientes empresa, las instalaciones en edificios complicados. Funciona un tiempo. Después ese técnico se cansa, se enferma o se va a la competencia, y el equipo descubre que nadie más aprendió a hacer lo difícil. Al revés, el técnico nuevo que solo recibe instalaciones sencillas nunca aprende las otras.

La **equidad** (*fairness*) en el despacho tiene tres dimensiones que conviene mirar por separado:

- **Cantidad.** Horas asignadas por día y por semana. Es la más fácil de medir y la que el asignador por reglas ya equilibra con la regla de menor carga.
- **Dificultad.** No es lo mismo un retiro de veinte minutos que una reparación intermitente de un cliente empresa. Algunos operadores le ponen a cada tipo de orden un puntaje de dificultad y vigilan que la suma semanal no se dispare para nadie.
- **Oportunidad.** Quién recibe las órdenes que enseñan, quién recibe las que pagan mejor (para los contratistas que cobran por orden, eso es su sueldo) y quién siempre termina en la zona más lejana.

Un algoritmo de asignación no es neutral: hace lo que dicen sus pesos. Si el único objetivo es cumplir citas al menor costo, va a sobrecargar al que nunca falla. Por eso los buenos FSM permiten agregar la equidad como un criterio más del puntaje y muestran, en la consola, la carga y la dificultad acumulada de cada técnico en la semana. Y por eso Leonor, la supervisora de campo de la zona Norte, revisa ese tablero cada viernes, no solo los indicadores de cumplimiento ([capítulo 15](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html)).

> **Un caso real.** Un operador FTTH de la región pasó de la asignación manual a una automática por puntaje, con mucho peso en la cercanía y en la tasa histórica de éxito de cada técnico. Las primeras semanas, las citas cumplidas y la resolución en la primera visita subieron. A los dos meses, tres de los mejores técnicos pidieron cambio de área o renunciaron: el algoritmo les daba todas las reparaciones difíciles porque eran los que mejor las resolvían, y sus días eran mucho más pesados que los del resto por el mismo sueldo. El operador agregó un tope semanal de dificultad por técnico y una regla que reservaba algunas órdenes complejas para los técnicos en formación, acompañados. El cumplimiento bajó un poco el primer mes y se recuperó cuando los nuevos aprendieron. La lección: el despacho optimiza lo que se le pide, y si no se le pide equidad, la consume.

> **En la práctica.** Si trabajas en atención y un cliente pregunta «¿por qué no viene el mismo técnico de la otra vez?», la respuesta casi siempre está en las reglas: otra zona, otra habilidad, otro turno, o la decisión deliberada de que una reincidencia la revise otra persona. Si trabajas con contratistas, la pregunta que más vale hacerse no es si cumplen sus órdenes, sino qué órdenes les están llegando: un contratista que solo recibe lo que sobra, en las zonas más lejanas y a las horas más incómodas, va a tener peores indicadores aunque trabaje igual de bien.

A las 17:00, Ismael cierra el día con treinta órdenes completadas, contando la reparación del Colegio Los Álamos, que Hugo terminó a las 12:37, con más de dos horas de margen sobre el contrato. El precio fue un retiro de Hugo que la urgencia empujó fuera de su ventana: el cliente recibió el aviso a tiempo y eligió pasarlo al miércoles. Ninguna de esas decisiones fue perfecta, y todas siguieron el mismo orden. La idea del capítulo es esta: **primero se filtra quién puede (habilidad y zona), después se elige quién conviene (carga, distancia y prioridad), y el plan se rehace cuando el día cambia.**

### Pruébate

- **¿Cuál es la diferencia entre una regla dura y una regla blanda de asignación? Da un ejemplo de cada una.**
  Respuesta: La regla dura no se puede romper y filtra quién puede hacer la orden (habilidad, zona, turno, capacidad). La blanda se pondera para elegir entre los que pueden (carga, cercanía, prioridad, continuidad).
- **Una instalación de la zona sur con cita a las 8:00 se queda sin técnico en el asignador por reglas, aunque hay técnicos en la zona. ¿Qué regla la dejó afuera y qué puede hacer el despachador?**
  Respuesta: El cupo en la franja: todos los que pueden ya tienen las 8:00 llena. El despachador puede estirar la franja de alguien, pasarle la orden a un contratista con margen o llamar al cliente para correr la cita.
- **¿Por qué conviene llenar primero a los técnicos propios en un día flojo y a los contratistas en uno cargado?**
  Respuesta: Porque el técnico propio cuesta lo mismo haga más o menos órdenes, mientras que el contratista cobra por orden cerrada; respetando, eso sí, el mínimo de órdenes que garantiza su contrato.
- **¿Qué ve el contratista de una orden y qué no?**
  Respuesta: Ve lo que el trabajo necesita: cliente, dirección, ventana, caja y puerto, materiales y checklist. No ve el plan ni el precio, la historia de pagos, las notas internas ni las órdenes de otras empresas.
- **¿Qué es el efecto en cadena en el despacho dinámico?**
  Respuesta: Que meter una urgencia en el día de un técnico corre sus visitas siguientes, y cada una empuja a la otra, hasta que alguna se sale de su ventana y se cae.
- **¿Por qué la consola debe mostrar la hora de la última sincronización de cada teléfono?**
  Respuesta: Porque si la app no sincroniza, la posición y los estados de ese técnico son viejos, y una orden que se le asigne no le llega hasta que vuelva la señal.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo funciona el método húngaro para resolver un problema de asignación y quién lo publicó?
   Pista: busca «método húngaro Kuhn 1955».
2. ¿Quién fue Henry Gantt y para qué se usaron sus diagramas por primera vez?
   Pista: busca «Henry Gantt historia diagrama».
3. ¿Qué dice la ley laboral de tu país sobre la tercerización de servicios y la responsabilidad de la empresa que contrata por los trabajadores del contratista?
   Pista: busca «tercerización laboral responsabilidad solidaria» y el nombre de tu país.
4. ¿Qué es un sesgo algorítmico y cómo puede aparecer en un sistema que reparte trabajo entre personas?
   Pista: busca «sesgo algorítmico gestión algorítmica del trabajo».
5. ¿Qué es un baremo de precios en los contratos de obras y servicios, y cómo se arma?
   Pista: busca «baremo de precios unitarios contrato de servicios».

### Para saber más

- [Problemas de asignación con OR-Tools (Google, inglés)](https://developers.google.com/optimization/assignment) · referencia
- [La fuerza de trabajo en campo, capítulo 9 de «OSS»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Vigilar, atender y reparar, capítulo 7 de «Arquitectura de los sistemas de un telco»](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html) · lectura
- [Módulo abierto de servicio en campo de la OCA para Odoo (GitHub)](https://github.com/OCA/field-service) · código

---

# Optimizar rutas: el problema de ruteo de vehículos en la calle

*Jorge tiene doce visitas. ¿En qué orden las hace? Parece una pregunta para resolver con sentido común, y tiene casi quinientos millones de respuestas posibles. Este capítulo explica por qué ordenar visitas es un problema difícil, cómo lo resuelven los programas sin probarlo todo y por qué la mejor ruta no siempre es la más corta.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html.

En el [capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html), Ismael, el despachador de la central Norte, decidió **quién** hace cada orden: a Jorge le tocaron doce visitas en la zona norte de Las Acacias. Ahora falta decidir **en qué orden**. Jorge sale de la central Norte, a unos tres kilómetros de la entrada del barrio, y tiene que pasar por doce casas, cada una con su ventana de cita, su duración y, algunas, con una condición especial: la clienta de la casa 190 solo puede de tarde.

Si Jorge las visita en el orden en que aparecen en la lista, maneja de un extremo al otro del barrio varias veces. Si va siempre a la casa más cercana, mejora, pero puede llegar tarde a una cita que estaba del otro lado. Lo que el FSM le propone cada mañana en la app es una ruta calculada por un programa que resuelve uno de los problemas más estudiados de la matemática aplicada. Este capítulo lo cuenta sin fórmulas: qué es, por qué es difícil, cómo lo resuelven los programas y qué hace falta para que la ruta sirva en la calle y no solo en el papel.

## El cartero y su reparto

> **Imagínalo así.** Piensa en un cartero con cien cartas para una mañana. Si las reparte en el orden en que vienen en la bolsa, cruza el barrio diez veces. Si las ordena antes de salir, calle por calle, hace el mismo reparto en la mitad del tiempo. El cartero con experiencia ni lo piensa: tiene el orden en la cabeza. Pero si un día le agregan veinte cartas certificadas que hay que entregar en mano, unas antes del mediodía y otras después de las tres, su orden de memoria deja de servir y tiene que sentarse a planear. Y si un vecino lo llama a media mañana para que pase de nuevo, planea otra vez, ya en la calle.

El cartero sin certificadas resuelve un problema de **orden**: qué casa va antes de cuál. El cartero con certificadas resuelve un problema de **orden con horarios**. Y si en lugar de un cartero son cuatro, que se reparten las cartas, el problema es de **reparto, orden y horarios** a la vez. Esas tres versiones tienen nombre y son, en ese orden, cada vez más difíciles. Un FSM resuelve casi siempre la tercera.

## Del viajante al ruteo de vehículos con ventanas de tiempo

La versión más simple se llama el **problema del viajante** (*traveling salesman problem*, **TSP**): una persona tiene que visitar una lista de lugares, una vez cada uno, y volver al punto de partida recorriendo la menor distancia posible. Es el cartero sin certificadas, o Jorge si solo le importara manejar poco.

Cuando hay varios vehículos que salen del mismo lugar y se reparten las visitas, el problema se llama **ruteo de vehículos** (*vehicle routing problem*, **VRP**). Ya no se decide solo el orden: también qué visitas le tocan a cada vehículo. En un FSM, cada técnico con su camioneta es un vehículo, y el punto de partida es la central o la bodega.

Cuando cada visita tiene una franja horaria en la que hay que llegar, el problema es un **ruteo de vehículos con ventanas de tiempo** (*vehicle routing problem with time windows*, **VRPTW**). Es el que resuelve un FSM todos los días: la cita de Elena es de 9:00 a 12:00, la de Carmen de 12:00 a 15:00, y llegar antes de la ventana significa esperar en la puerta, mientras que llegar después significa una cita incumplida.

*Diagrama: **Las mismas doce visitas, dos rutas.** Dos veces el mapa de la zona norte de Las Acacias, con sus 16 manzanas en dos filas de ocho y la entrada del barrio arriba, por donde llega la camioneta desde la central Norte. Doce casas marcadas con su número. Arriba, la ruta en el orden en que llegaron las órdenes: la línea cruza el barrio de punta a punta varias veces y se cruza consigo misma. Abajo, la ruta optimizada: recorre las casas en una vuelta sin cruces. Junto a cada título, los kilómetros dentro del barrio (5,36 contra 2,33) y los minutos de manejo y estacionamiento, con la regla de 20 km/h y 3 minutos para estacionar en cada casa.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-1))

La teoría de estos problemas, sus formulaciones y los métodos para resolverlos son del curso [Investigación de operaciones](https://aaramirez.github.io/investigacion-de-operaciones/temario.html), que les dedica sus capítulos de rutas, de programación entera y de heurísticas. Aquí importa lo que el despacho y el técnico necesitan saber: qué datos entran, qué sale, por qué el resultado no es siempre el mismo y qué hace que una ruta calculada falle en la calle.

Lo que entra al programa de rutas, en un FSM, son cinco cosas:

1. **Las visitas**: dónde está cada casa, cuánto dura el trabajo (una instalación de Fibra Ejemplo, una hora y media; una reparación, unos 45 minutos; un retiro, 20) y su ventana de cita.
2. **Los técnicos**: dónde empieza y termina cada uno, su turno, su almuerzo y sus habilidades.
3. **La matriz de tiempos**: cuánto se tarda de cada lugar a cada otro (una sección más abajo).
4. **Las reglas duras**: lo que no se puede violar, como «la reparación de fibra solo la hace quien tiene equipo de empalme».
5. **El objetivo**: qué se quiere minimizar. Casi nunca son solo los kilómetros: suele ser una suma de manejo, citas incumplidas (con un costo muy alto) y horas extra.

Y lo que sale es, para cada técnico, la lista ordenada de sus visitas con la hora estimada de llegada a cada una. Esa lista es la que Jorge ve en su app a las 8:30 ([capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)).

## Por qué no se prueban todas las combinaciones

Si el problema es elegir un orden, ¿por qué no probar todos los órdenes posibles y quedarse con el mejor? Porque son demasiados.

Con tres visitas hay seis órdenes posibles: A-B-C, A-C-B, B-A-C, B-C-A, C-A-B y C-B-A. Con cuatro, 24. Cada visita nueva multiplica: la cantidad de órdenes con *n* visitas es el **factorial** de *n* (se escribe *n*!), el producto 1 × 2 × 3 × … × *n*. Crece así:

| Visitas | Órdenes posibles | Probando mil millones por segundo |
|---|---|---|
| 4 | 24 | instantáneo |
| 8 | 40.320 | instantáneo |
| 12 | 479.001.600 | medio segundo |
| 15 | unos 1,3 billones | 22 minutos |
| 20 | unos 2,4 trillones | 77 años |
| 30 | unos 2,7 × 10³² | mucho más que la edad del universo |

Las doce visitas de Jorge todavía se pueden probar todas con una computadora rápida. Pero el problema de Ismael no son las doce de Jorge: son las treinta del día repartidas entre ocho técnicos, con ventanas. Ahí hay que elegir, además del orden, qué visita va a qué técnico, y el número de combinaciones queda muy por encima de la última fila. Ninguna computadora del mundo lo prueba todo.

*Diagrama: **Cuántas rutas posibles hay.** Barras horizontales en escala logarítmica, una por cantidad de visitas (4, 8, 12, 15, 20 y 30), con la cantidad de órdenes posibles. Cada marca del eje multiplica por mil. Una línea vertical marca lo que una computadora puede probar en un minuto, a mil millones de órdenes por segundo: las barras de 4, 8 y 12 visitas quedan a la izquierda, las de 15, 20 y 30 la cruzan. A la derecha de cada barra, el tiempo que tardaría probarlas todas.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-2))

Los matemáticos tienen una forma precisa de decir esto: el TSP y el VRP son problemas **NP-difíciles** (*NP-hard*), una familia de problemas para los que no se conoce ningún método que encuentre siempre la mejor respuesta en un tiempo razonable cuando el problema crece. No significa que no se puedan resolver bien. Significa que, para problemas grandes, se resuelven **casi** óptimamente, con métodos que no garantizan la mejor respuesta pero encuentran una muy buena en segundos.

Para problemas medianos existe además un camino intermedio: los **métodos exactos** (*exact methods*), como la programación dinámica o la ramificación y acotamiento, que evitan probar combinaciones que ya se sabe que no pueden ganar. Con ellos se resuelve exactamente un día de doce visitas en milisegundos, y un TSP de miles de ciudades con mucha paciencia. Pero en el despacho, donde el plan se rehace varias veces al día, se usan las heurísticas de la sección siguiente.

## Heurísticas que funcionan

Una **heurística** (*heuristic*) es una regla práctica que encuentra una buena respuesta rápido, sin garantizar que sea la mejor. Los programas de rutas combinan dos tipos: las que **construyen** una ruta desde cero y las que **mejoran** una ruta que ya existe.

*Diagrama: **Construir y mejorar.** Tres paneles con las mismas seis casas. En el primero, el vecino más cercano: desde la entrada, la ruta va siempre a la casa más cercana que falta, y al final tiene que volver de lejos; las flechas están numeradas en el orden en que se eligen. En el segundo, la inserción: una ruta de tres casas y una casa nueva que se mete entre las dos vecinas donde menos alarga el recorrido, con el costo de cada lugar posible anotado. En el tercero, el 2-opt: una ruta que se cruza a sí misma, la «X» marcada, y la misma ruta después de invertir el tramo del medio, sin cruce y más corta.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-3))

**El vecino más cercano** (*nearest neighbor*). Desde donde estás, ve a la casa más cercana que te falta; repite hasta terminar. Es lo que hace un técnico con experiencia sin pensarlo, y da rutas razonables, típicamente un 20 a 25 % más largas que la óptima. Su defecto es el final: después de recoger todo lo cercano, las últimas casas quedan dispersas y el regreso es largo.

**La inserción** (*insertion*). Se arranca con una ruta corta y se van agregando casas una por una, cada una en el lugar de la ruta donde menos tiempo agrega. Funciona muy bien con ventanas de tiempo, porque al insertar se puede comprobar si la casa nueva y todas las siguientes siguen llegando a tiempo. Es la base de casi todos los despachos automáticos, y también la forma en que se mete una urgencia en una ruta que ya está en marcha ([capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html)).

**La búsqueda local** (*local search*). Se toma una ruta y se le hacen cambios pequeños: mover una casa a otro lugar, intercambiar dos casas entre técnicos, invertir un tramo. Si el cambio mejora, se queda; si no, se deshace. El cambio más famoso es el **2-opt**: toma dos tramos de la ruta que se cruzan y los «descruza» invirtiendo lo que hay entre ellos. Una ruta sin cruces casi siempre es más corta que una con cruces, y el ojo humano lo ve al instante en un mapa.

La búsqueda local tiene una trampa: puede quedar atascada en una ruta que ningún cambio pequeño mejora, aunque exista una mucho mejor con un cambio grande. A eso se le llama un **óptimo local** (*local optimum*). Las **metaheurísticas** (*metaheuristics*), como la búsqueda tabú o el recocido simulado, son reglas para escapar de esas trampas: a veces aceptan un cambio que empeora, para explorar otra zona. Son lo que hace que un programa de rutas mejore su respuesta mientras más tiempo lo dejas pensar.

Ordénalo tú primero y compara.

> **Laboratorio interactivo: Ordena el reparto**
>
> Toca las casas de Jorge en el mapa de Las Acacias en el orden en que las visitarías, saliendo de la entrada del barrio. Mira los kilómetros y los minutos de tu ruta y compáralos con la del vecino más cercano y con la óptima. Después busca el cruce en tu ruta y piensa qué cambiaría el 2-opt.
>
> Las líneas unen las casas en recta para que se lean; los metros se cuentan por las calles (en una grilla no se va en diagonal). Velocidad de 20 km/h dentro del barrio y 3 minutos para estacionar en cada casa, como en el código de ejemplo del curso. La ida y la vuelta a la central Norte (unos 6 km) son iguales para todas las rutas y no se cuentan.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-lab-1

### Las herramientas: solvers de rutas

Nadie programa estas heurísticas desde cero en un FSM. Se usa un **solver** (*solver*, programa que resuelve), una biblioteca especializada que recibe las visitas, los técnicos, la matriz y las reglas y devuelve las rutas. Hay opciones abiertas y gratuitas, como **OR-Tools** de Google (la de la práctica de este capítulo), VROOM o jsprit, y motores comerciales dentro de las plataformas de campo: las de Salesforce Field Service, Dynamics 365 Field Service y Oracle Field Service traen su propio optimizador de rutas.

Todos funcionan igual en lo esencial: construyen una solución inicial con una heurística, la mejoran con búsqueda local y metaheurísticas durante el tiempo que se les dé, y devuelven la mejor que encontraron. Por eso dos corridas con distinto tiempo pueden dar rutas distintas, y por eso el tiempo de búsqueda es un parámetro que el despacho decide: unos segundos para reacomodar una urgencia; varios minutos para el plan de la noche anterior.

### Práctica (en la terminal): Rutea cuatro técnicos y treinta visitas con OR-Tools

Vas a usar el código de ejemplo del curso, `fsm-ejemplo`, para resolver con OR-Tools el ruteo de las treinta visitas del martes 10 de noviembre en Las Acacias, con ventanas de cita, duraciones por tipo de orden y habilidades, y ver qué pasa cuando le das más tiempo de búsqueda al solver o más técnicos. Necesitas Python 3.11 o más nuevo. Descarga el código de [fsm-ejemplo.zip](https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip), descomprímelo y abre una terminal en la carpeta `fsm-ejemplo`. Si ya preparaste el entorno en un capítulo anterior, empieza por el paso que lo activa.

```
# Windows
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap06.rutas --segundos 1 5 20
python -m cap06.rutas --tecnicos 6
python -m cap06.rutas --tecnicos 6 --rutas

# macOS y Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python datos/generar_datos.py
python -m cap06.rutas --segundos 1 5 20
python -m cap06.rutas --tecnicos 6
python -m cap06.rutas --tecnicos 6 --rutas
```

1. Lee `cap06/rutas.py`: arma la matriz de tiempos con la distancia por las calles a 20 km/h, le da a OR-Tools la ventana de cita, la duración y la habilidad de cada visita y el turno de cada técnico, y le permite dejar una visita afuera pagando una multa enorme: esa es una cita incumplida.
2. Corre la primera línea: resuelve con cuatro técnicos (Jorge, Marta, Hugo y Ramón) y con 1, 5 y 20 segundos de búsqueda. Anota los kilómetros y las citas incumplidas de cada fila.
3. Corre la segunda con seis técnicos, y la tercera para ver la ruta de cada uno con su hora de llegada a cada casa.

**Qué observar:** con cuatro técnicos, más tiempo de búsqueda baja un poco los kilómetros (de unos 30,1 a 29,5), pero las cinco citas incumplidas no se mueven: no es un problema de búsqueda, es que cuatro personas no alcanzan para treinta visitas con esas ventanas. Con seis técnicos no queda ninguna afuera, aunque se manejan más kilómetros, porque cada camioneta suma su ida y vuelta a la central Norte. Esa es la idea del capítulo en números: el solver prefiere manejar más antes que incumplir una cita, y cuando ni así le alcanza, lo que falta es gente, no tiempo de cálculo.

## Distancias reales: la matriz de tiempos

Hasta aquí hablamos de «la distancia de una casa a otra» como si fuera obvia. No lo es. La línea recta entre dos puntos del mapa no sirve: los autos no atraviesan manzanas, las calles tienen sentido único, hay que estacionar y a las 8 de la mañana el tránsito no es el de las 11.

Lo que usa el solver es una **matriz de tiempos** (*time matrix*): una tabla con una fila y una columna por cada lugar (la central, cada casa) y, en cada celda, cuántos minutos se tarda de la fila a la columna. Con treinta visitas y la central son 31 × 31 = 961 celdas.

*Diagrama: **De la línea recta a la matriz de tiempos.** A la izquierda, dos casas de Las Acacias, A y B, en manzanas distintas: la línea recta entre ellas mide 300 m, pero por las calles el camino tiene 435 m porque hay que rodear la manzana; con 20 km/h y 3 minutos para estacionar, son unos 4,3 minutos. A la derecha, una matriz de 4 × 4 (la central y las casas 14, 54 y 120) con los minutos de cada lugar a cada otro. Dos celdas resaltadas muestran que la matriz no es simétrica: de la casa 54 a la 120 se tarda 5 minutos y de la 120 a la 54, 7, por una calle de sentido único. Abajo, dos versiones de la misma celda de la central a la casa 14: 12 minutos a las 11:00 y 18 a las 8:00, con tránsito.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-4))

¿De dónde sale la matriz? De un **motor de ruteo** (*routing engine*), un programa que conoce el mapa de calles y calcula el camino más corto entre dos puntos. Hay servicios comerciales, como las API de rutas de Google Maps, HERE o Mapbox, que además conocen el tránsito según la hora; y hay motores abiertos que corren con el mapa libre de **OpenStreetMap**, como OSRM, Valhalla o GraphHopper. Un FSM pide la matriz cada mañana para las visitas del día, y la pide de nuevo cuando el plan cambia.

Tres detalles que separan una ruta de papel de una que funciona:

- **El tiempo de estacionar y caminar.** De la camioneta a la puerta, con la escalera y la caja de herramientas, se van dos o tres minutos que el mapa no ve. Se suman a cada visita.
- **La hora del día.** La misma calle tarda el doble a las 8:00 que a las 11:00. Una matriz que no lo sabe pone las primeras visitas demasiado cerca unas de otras.
- **La asimetría.** Ir de A a B no siempre tarda lo mismo que de B a A: calles de un solo sentido, retornos, cruces sin giro a la izquierda.

### Práctica (en el navegador): Mira la diferencia entre línea recta y camino real

Vas a usar el planificador de rutas de OpenStreetMap, gratuito y sin registro, para comparar la distancia en línea recta con la distancia por las calles en tu propio barrio.

1. Abre [openstreetmap.org](https://www.openstreetmap.org) y busca tu barrio.
2. Toca el ícono de indicaciones (las flechas junto a la caja de búsqueda). Elige dos puntos cercanos, separados por un par de manzanas, y el medio «Coche».
3. Anota la distancia y el tiempo que propone. Cambia el motor de ruteo en la lista (OSRM, GraphHopper, Valhalla) y compara.
4. Invierte el origen y el destino con el botón de las flechas y mira si cambia.
5. Con la herramienta de medir distancias (clic derecho sobre el mapa, «Medir distancia»), mide la línea recta entre los mismos dos puntos.

**Qué observar:** el camino por las calles es casi siempre bastante más largo que la línea recta, y a veces la ida y la vuelta no miden lo mismo por las calles de sentido único. Los distintos motores pueden dar tiempos distintos porque cada uno supone velocidades diferentes. Nada de esto conoce el tránsito de ese momento: es la diferencia entre una matriz «de mapa» y una que sabe la hora.

## Restricciones de la vida real

El problema de los libros tiene visitas y distancias. El de la calle tiene, además, todo esto, y cada cosa es una **restricción** (*constraint*) más para el solver:

- **Ventanas de cita.** La más importante. Una ventana angosta le da al cliente certeza y le quita al solver libertad. El costo se ve claro en el laboratorio de abajo.
- **El almuerzo.** Una pausa de una hora entre las 12:00 y las 14:00, en la que el técnico no está en ninguna casa. Para el solver, es una «visita» sin lugar fijo que dura una hora y tiene ventana.
- **Habilidades.** No todas las visitas las puede hacer cualquiera. Raúl solo hace reparaciones y retiros; la reparación de un empalme pide equipo de fusión. El solver no puede darle a un técnico una visita que no sabe hacer. Este filtro lo hace primero la asignación ([capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html)); el solver lo respeta.
- **Volver a la bodega por material.** Si una camioneta lleva cuatro ONT y el técnico tiene seis instalaciones, en algún momento tiene que pasar por la bodega. El solver puede modelarlo como una **capacidad** (*capacity*) de la camioneta, que se repone en una parada. El stock de la camioneta es tema del [capítulo 9](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html).
- **Prioridades.** Una reparación de un cliente empresa con contrato de cuatro horas pesa más que una instalación que puede pasar a mañana. Se modela con penalizaciones distintas por no atender cada visita.
- **El cliente que solo puede de tarde.** La clienta de la casa 190 tiene ventana de 15:00 a 18:00 aunque viva al lado de la primera visita. La ruta más corta pasaría por su puerta a las 9:30; la que sirve vuelve a las 15:00.

Cada restricción hace la ruta más larga que la del problema de los libros, y eso está bien: el objetivo no es manejar poco, es **cumplir las citas manejando lo menos posible**.

> **Laboratorio interactivo: Ventanas que aprietan**
>
> Treinta visitas de un día en Las Acacias, con sus duraciones. Angosta las ventanas de cita de cuatro horas a una y mira cuántos técnicos hacen falta para cumplirlas todas, cuánto tiempo pasan esperando en las puertas y cuánto manejan. Prueba también qué pasa si las instalaciones duran media hora más.
>
> Treinta visitas (20 instalaciones, 8 reparaciones de 45 min y 2 retiros de 20 min, las duraciones del código de ejemplo) en las 32 manzanas de Las Acacias. Cada cliente tiene una hora preferida y la ventana se centra en ella; el técnico tiene que llegar dentro de la ventana y terminar antes de las 18:00. Las rutas se arman por inserción, como en el capítulo; para simplificar, sin almuerzo y saliendo todos a las 9:00 desde la entrada del barrio.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-lab-2

## Rehacer la ruta durante el día y calcular la hora de llegada

El plan de las 8:30 es el mejor que se pudo hacer con lo que se sabía a las 8:30. A las 10:00 ya cambió algo: una instalación se alargó cuarenta minutos, un cliente no estaba, entró una reparación urgente. El FSM tiene dos formas de reaccionar:

**Reoptimizar.** Volver a correr el solver con lo que queda del día: las visitas que faltan, la posición actual de cada técnico, las citas ya confirmadas. Es poderoso, pero tiene un costo humano: si cada media hora la app le cambia el orden al técnico, el técnico deja de creerle. Por eso los despachos fijan reglas: la visita en curso y la siguiente no se mueven; solo se reoptimiza cuando el atraso supera cierto umbral o cuando entra algo nuevo.

**Insertar.** Cuando entra una urgencia, en lugar de rehacer todo, se busca el técnico y el lugar de su ruta donde la urgencia cabe con menos daño, con la misma heurística de inserción de arriba. Es lo que el [capítulo 5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html) llama despacho dinámico.

*Diagrama: **Rehacer la ruta y avisar la hora.** Cinco participantes: la app de Jorge, el FSM, el motor de ruteo, el solver y el CRM. ① La app manda «terminé la casa 54» con la hora y la posición: 40 minutos más tarde de lo previsto. ② El FSM detecta que el atraso supera el umbral de 30 minutos. ③ Pide al motor de ruteo los tiempos actualizados desde la posición de Jorge y ④ recibe la matriz. ⑤ Le pide al solver que reordene lo que falta, con la siguiente visita fija, y ⑥ recibe la ruta nueva con las horas estimadas. ⑦ El FSM manda la ruta a la app y ⑧ publica las horas nuevas; el CRM avisa a los clientes cuya hora cambió más de quince minutos. A la derecha, las fases: detectar, recalcular y avisar.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html#06-diagrama-5))

La **hora estimada de llegada** (*estimated time of arrival*, **ETA**) que ve el cliente sale de esa misma ruta: la hora de fin de la visita anterior más el tiempo de viaje de la matriz. Por eso es tan buena como la ruta. Si la matriz no conoce el tránsito, la ETA de la mañana es optimista; si la duración de las instalaciones está mal estimada, todas las ETA de la tarde se corren. Los operadores que dan ETA confiables recalculan con cada evento de la app (salida, llegada, cierre) y solo avisan al cliente cuando el cambio es grande, para no mandarle diez mensajes. El aviso «el técnico va en camino» lo manda el CRM con la hora que le pasa el FSM ([capítulo 16](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html)).

> **Un caso real.** Un operador FTTH de la región incorporó un optimizador de rutas y, en las primeras semanas, los kilómetros por técnico bajaron mucho, pero las citas incumplidas subieron. Al revisar, encontraron dos causas. La matriz usaba velocidades de mapa sin tránsito, así que las rutas de la mañana eran imposibles. Y la duración de las instalaciones estaba cargada con el promedio de técnicos con experiencia, cuando la mitad de las cuadrillas eran nuevas. Corrigieron las dos cosas: una matriz con tiempos según la hora y duraciones por técnico, aprendidas de los cierres de los últimos meses. Las citas cumplidas volvieron a subir, y los kilómetros quedaron un poco por encima de los de la primera semana. La lección: un optimizador minimiza lo que le pides con los datos que le das; si los datos mienten, la ruta óptima también.

> **En la práctica.** Si atiendes clientes, la hora estimada que ves en el CRM no es un número que alguien escribió: es el resultado de una ruta, y se mueve cuando la ruta se mueve. Antes de prometer «el técnico llega a las 11», mira si la ruta ya se recalculó y cuántas visitas tiene el técnico antes. Y si trabajas en despacho, desconfía de una ruta que se ve perfecta en el mapa a las 7:30: pregúntate si la matriz sabe que a las 8:00 hay tránsito y si las duraciones son las de los técnicos que salen hoy.

Jorge empieza su día con doce visitas en un orden que ningún humano habría calculado de memoria, y lo termina con once en un orden distinto, porque una reparación se alargó y una cita se cayó. Las dos rutas fueron óptimas para lo que se sabía en su momento. La idea del capítulo es esta: **las rutas se optimizan con restricciones reales y se recalculan durante el día; la mejor ruta es la que cumple las citas, no la más corta.**

### Pruébate

- **¿Qué diferencia hay entre el problema del viajante y el ruteo de vehículos con ventanas de tiempo?**
  Respuesta: El viajante es una sola persona que ordena sus visitas para recorrer la menor distancia. El ruteo con ventanas reparte las visitas entre varios vehículos, decide el orden de cada uno y exige llegar a cada casa dentro de su franja horaria.
- **¿Cuántos órdenes posibles hay para visitar cinco casas?**
  Respuesta: 5! = 1 × 2 × 3 × 4 × 5 = 120.
- **¿Por qué un programa de rutas puede dar una ruta mejor si lo dejas pensar diez segundos en lugar de uno?**
  Respuesta: Porque construye una solución inicial con una heurística y después la mejora con búsqueda local y metaheurísticas mientras tenga tiempo; con más tiempo explora más cambios y escapa de más óptimos locales.
- **¿Qué hace el 2-opt?**
  Respuesta: Toma dos tramos de la ruta que se cruzan y los descruza invirtiendo el orden de las visitas entre ellos. La ruta sin cruce casi siempre es más corta.
- **¿Por qué la matriz de tiempos no puede ser la distancia en línea recta?**
  Respuesta: Porque los vehículos van por las calles: rodean manzanas, respetan sentidos únicos, estacionan y sufren el tránsito según la hora. La línea recta subestima el tiempo y hace rutas imposibles.
- **Angostar las ventanas de cita de tres horas a una, ¿qué le cuesta al operador?**
  Respuesta: Más técnicos o menos visitas por técnico: con ventanas angostas los técnicos esperan en las puertas y el solver tiene menos libertad para ordenar, así que hace falta más gente para cumplir las mismas citas.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué significa que un problema sea NP-difícil y qué es la pregunta «P contra NP», uno de los problemas abiertos más famosos de la matemática?
   Pista: busca «P versus NP problemas del milenio».
2. ¿Cómo funciona el algoritmo de Dijkstra, que usan los motores de ruteo para encontrar el camino más corto en un mapa de calles?
   Pista: busca «algoritmo de Dijkstra camino más corto».
3. ¿Qué es el método de ahorros de Clarke y Wright y por qué se sigue usando desde 1964 para repartir visitas entre vehículos?
   Pista: busca «Clarke Wright savings algorithm».
4. ¿Cómo estiman las aplicaciones de mapas el tránsito de una calle en tiempo real con los teléfonos de los conductores?
   Pista: busca «estimación de tráfico datos de teléfonos móviles».
5. ¿Qué es el recocido simulado y de dónde viene su nombre?
   Pista: busca «recocido simulado metalurgia algoritmo».

### Para saber más

- [Problemas de ruteo de vehículos con OR-Tools (Google, inglés)](https://developers.google.com/optimization/routing/vrp) · referencia
- [Ventanas de tiempo en OR-Tools (Google, inglés)](https://developers.google.com/optimization/routing/vrptw) · referencia
- [El problema del viajante, en la Universidad de Waterloo (inglés)](https://www.math.uwaterloo.ca/tsp/) · lectura
- [Planificador de rutas de OpenStreetMap](https://www.openstreetmap.org/directions) · herramienta
- [La fuerza de trabajo en campo, capítulo 9 de «OSS»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura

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

---

# Garantías: del equipo, de la mano de obra y el reclamo al fabricante

*Cuando una casa vuelve a fallar, alguien paga la visita y el equipo. Este capítulo muestra cómo un FSM decide si la visita está en garantía, a quién se le carga y cómo viaja la ONT fallada hasta el fabricante y de vuelta.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html.

Diez de abril, ocho y media de la mañana. Ismael, el despachador de la central Norte, tiene en la bandeja una reparación nueva: la casa 333 de Las Acacias se quedó sin servicio anoche. La app le muestra algo que hace un año no mostraba: «Instalada hace 20 días por Cuadrillas del Valle. Posible garantía de mano de obra».

Ismael le asigna la orden a Raúl. A las once, Raúl llega, mide en la roseta y encuentra el problema en un minuto: el conector de la acometida quedó sucio y mal armado, con polvo en la punta. Lo rehace, mide −21,5 dBm y cierra con el código de causa `INST-CONECTOR-SUCIO`. Con ese cierre, el FSM confirma la garantía: la visita no le cuesta nada a la clienta, pero tampoco a Fibra Ejemplo. Se le carga a Cuadrillas del Valle, que hizo la instalación, y va a aparecer como un descuento en su liquidación del mes.

La misma semana, Marta cubre una guardia en un barrio vecino de la central Norte, encendido mucho antes que Las Acacias, y cambia una ONT que se apagó y no volvió a encender. El código de causa es `EQUIPO-ONT-FALLA`, falla del equipo. Esa ONT lleva 18 meses instalada y el fabricante cubre doce: ya no está en garantía. Paga el operador.

Dos fallas, dos respuestas distintas, y en las dos la decisión salió de los datos de la orden original. Este capítulo cuenta cómo se toma esa decisión, qué cambia en la orden cuando hay garantía y cómo se devuelve al fabricante el equipo que falló.

## La garantía del electrodoméstico

> **Imagínalo así.** Compras una lavadora y te la instala un técnico de la tienda. Si a los seis meses el motor se quema, responde el fabricante: es el aparato. Si a la semana gotea porque la manguera quedó floja, responde el instalador: es cómo la dejó. Si la inundas porque metiste una alfombra que no correspondía, no responde nadie más que tú. Y para saber cuál de los tres casos es, el servicio técnico pregunta siempre lo mismo: cuándo la compraste, quién la instaló y qué tiene.

En un operador pasa exactamente lo mismo, con una diferencia: la ONT no es del cliente. En casi todos los planes residenciales el equipo se entrega en **comodato** (*equipment on loan*): sigue siendo del operador, y el cliente lo usa mientras tenga el servicio. Por eso la garantía, en el día a día, no es una conversación con el cliente sino entre empresas: el operador, el contratista que instaló y el fabricante del equipo.

El cliente sí entra en un caso: cuando la falla la causó él. Ahí el operador puede decidir cobrar el latiguillo o el equipo, o no hacerlo. Esa decisión es comercial y se toma en el CRM, como se verá al final.

## Garantía del equipo y garantía de la mano de obra

Hay dos garantías, con dos relojes distintos.

La **garantía del equipo** (*equipment warranty*, *hardware warranty*) la da el **fabricante** (*manufacturer*) y cubre las fallas del aparato: una ONT que no enciende, una fuente que se quema, un puerto óptico que deja de transmitir. En Fibra Ejemplo, el contrato con los fabricantes de las ONT de las marcas A, B y C dice que cubren **365 días desde la instalación**. No todos los contratos cuentan igual: muchos fabricantes cuentan el plazo desde que entregan el lote, y entonces una ONT que pasó seis meses en un estante ya gastó seis meses de garantía antes de llegar a una casa. Fibra Ejemplo negoció contar desde la instalación, y por eso necesita la fecha de cierre de cada orden.

La **garantía de la mano de obra** (*workmanship warranty*) la da **quien hizo el trabajo** y cubre lo que quedó mal hecho: un conector sucio o mal armado, una acometida tensada o mal fijada, una roseta floja, un equipo mal ubicado. En Fibra Ejemplo son **30 días corridos desde el cierre de la instalación**. Si el trabajo lo hizo Cuadrillas del Valle, el contrato dice que la visita para corregirlo la paga el contratista. Si lo hizo un técnico propio, como Jorge o Marta, la paga el operador, pero cuenta en el puntaje de calidad del técnico (capítulo [Auditoría de calidad](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html)).

Las dos tienen **exclusiones** (*exclusions*), las situaciones que no cubren aunque estén dentro del plazo:

- **Daño del cliente o de terceros**: el latiguillo pisado bajo el sillón, la ONT que se cayó, el perro que mordió la acometida.
- **Causas externas**: un rayo o una sobretensión, una inundación, un poste derribado por un camión. Muchos contratos de fabricante las llaman **fuerza mayor** (*force majeure*).
- **Equipo manipulado**: la etiqueta de la serie adulterada o arrancada, la carcasa abierta.
- **Fallas de la red del operador**: la tarjeta 5 de la `OLT-NORTE-1` que se cae un domingo no es culpa del instalador ni del fabricante de la ONT.

*Diagrama: **Dos relojes que arrancan el mismo día.** Una línea de tiempo de un año y medio para la ONT de la casa 333, instalada por Cuadrillas del Valle el 21 de marzo de 2026. Los dos relojes empiezan ese día, el día 0. Arriba, el reloj del fabricante: cubre 365 días, hasta el 21 de marzo de 2027. Abajo, el reloj de la mano de obra: cubre 30 días, hasta el 20 de abril. Una marca naranja en el 10 de abril, día 20, cae dentro de los dos relojes: el código de causa decide cuál aplica. Debajo, punteado, cómo se vería el reloj del fabricante si contara desde la entrega del lote: empezaría antes y vencería antes. Abajo, las cuatro exclusiones, que no cubre ningún reloj.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-diagrama-1))

Los plazos de este capítulo son los de Fibra Ejemplo, elegidos para el curso. Cada operador negocia los suyos: hay fabricantes que dan doce meses, otros que dan treinta y seis, y contratos de mano de obra de treinta, sesenta o ciento ochenta días. Lo que no cambia es la estructura: **un reloj por responsable, cada uno con su fecha de inicio, y el código de causa como llave.**

## Cómo se determina: cuatro datos de la orden original

Cuando llega una reparación, el FSM no tiene que preguntarle nada al cliente para saber si puede ser garantía. Le basta con buscar la orden original de esa casa y leer cuatro datos:

1. **La fecha de cierre de la instalación.** Arranca los dos relojes, el de la mano de obra y el del equipo. Sale de la historia de estados de la orden, del momento en que pasó a completada (capítulo [El ciclo de vida de la orden](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html)).
2. **El serial instalado.** Con él se sabe qué equipo es, de qué fabricante y de qué lote, que es a quien se le reclama. Si el serial está mal registrado, como en la casa 231, la garantía se reclama sobre el equipo equivocado.
3. **El técnico y la empresa que hicieron la instalación.** Dicen a quién se le carga la mano de obra.
4. **El código de causa de la orden nueva.** Dice qué falló: el equipo, la instalación, la casa del cliente, la red o nada. Lo pone el técnico que repara al cerrar, con el catálogo del capítulo [Cierre y códigos](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html).

Los tres primeros están en la orden original y se conocen apenas entra el reclamo; el cuarto se conoce recién al cerrar la reparación. Por eso la garantía se decide dos veces: **al abrir**, como «posible garantía», para darle prioridad y avisar al responsable; y **al cerrar**, con el código de causa, como garantía confirmada o descartada.

*Diagrama: **El árbol de la garantía.** Arriba, la orden de reparación cerrada con su código de causa. Cinco ramas, una por familia de causa. `EQUIPO`: ¿pasaron 365 días o menos desde la instalación? Si sí, garantía del equipo y RMA al fabricante; si no, paga el operador. `INST` (instalación): ¿pasaron 30 días o menos desde la instalación? Si sí, garantía de mano de obra, que se carga al contratista o, si fue un técnico propio, la absorbe el operador y cuenta en su calidad; si no, paga el operador. `CASA` (casa del cliente): sin garantía, el CRM decide si se cobra. `RED` (red del operador): sin garantía, paga el operador. `SIN-FALLA` (sin falla encontrada): sin garantía, paga el operador y la casa queda en observación.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-diagrama-2))

## Quién paga

Con los cuatro datos, la respuesta cabe en una tabla. Es la que el FSM de Fibra Ejemplo tiene escrita como reglas:

| Causa de la orden nueva | Dentro del plazo | Garantía | La visita la paga | El equipo lo repone |
|---|---|---|---|---|
| Equipo (`EQUIPO-…`) | 365 días desde la instalación | del equipo | el operador | el fabricante, con un RMA |
| Equipo (`EQUIPO-…`) | fuera de plazo | ninguna | el operador | el operador |
| Instalación (`INST-…`), contratista | 30 días desde la instalación | de mano de obra | Cuadrillas del Valle | — |
| Instalación (`INST-…`), técnico propio | 30 días desde la instalación | de mano de obra | el operador (cuenta en calidad) | — |
| Instalación (`INST-…`) | fuera de plazo | ninguna | el operador | — |
| Casa del cliente (`CASA-…`) | cualquiera | ninguna | el operador; el CRM decide si cobra | el CRM decide |
| Red (`RED-…`) o sin falla (`SIN-FALLA`) | cualquiera | ninguna | el operador | — |

Fíjate en la segunda fila con atención: **cuando la garantía del equipo vence, la paga el operador, no el cliente.** El cliente tiene la ONT en comodato y su contrato dice que el operador le mantiene el servicio. Y en la primera, aunque el fabricante reponga la ONT, la visita sigue siendo del operador: los fabricantes reponen equipos, no pagan técnicos.

Abre las órdenes de seis casas de Las Acacias y mira cómo cambia la respuesta al mover un solo dato.

> **Laboratorio interactivo: ¿Está en garantía?**
>
> Elige una de las seis reparaciones de Las Acacias. Mira en la línea de tiempo cuándo se instaló, hasta cuándo corre cada reloj y cuándo falló. Mueve la fecha de la falla, cambia la causa o quién hizo la instalación, y mira qué garantía aplica, quién paga la visita, quién repone el equipo y a quién se le carga.
>
> Reglas de Fibra Ejemplo: equipo 365 días y mano de obra 30 días, los dos desde el cierre de la instalación (el día 0), con el último día incluido.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-lab-1

Las reglas se escriben una vez y se prueban con los casos límite. El caso límite de cualquier garantía es el día exacto en que vence: ¿la acometida que falla el día 30 está cubierta? Si el contrato no lo dice, la discusión con el contratista va a durar más que la reparación. En Fibra Ejemplo el contrato dice «el día de la instalación es el día 0 y el día 30 todavía está cubierto», y el código tiene que decir lo mismo.

### Práctica (en la terminal): Las reglas de garantía en Python, con pruebas

Vas a escribir las reglas de garantía de Fibra Ejemplo como una función y a probarlas con **pytest**, la herramienta de pruebas más usada en Python, sobre los casos límite. Necesitas Python 3.11 o más nuevo. Crea una carpeta vacía, instala pytest y guarda ahí los dos archivos de abajo. La solución completa, con más casos, está en la carpeta `cap12` del código de ejemplo del curso (`fsm-ejemplo.zip`).

```
python -m pip install pytest
python -m pytest -q
```

Primer archivo, `garantia.py`:

```
"""Reglas de garantía de Fibra Ejemplo: del equipo (fabricante) y de la mano de obra (quien instaló)."""
from dataclasses import dataclass
from datetime import date

PLAZO_EQUIPO = 365        # días desde la instalación
PLAZO_MANO_DE_OBRA = 30   # días desde la instalación

@dataclass
class Instalacion:
    cierre: date          # día en que se cerró la orden de instalación (día 0)
    empresa: str          # "propio" o "Cuadrillas del Valle"
    serial: str

@dataclass
class Decision:
    garantia: str         # "equipo", "mano de obra" o "ninguna"
    cargo: str            # a quién se carga el costo

def dentro_del_plazo(desde: date, hasta: date, plazo: int) -> bool:
    """El día 0 es el día de inicio; el último día cubierto es el día `plazo`."""
    return 0 <= (hasta - desde).days <= plazo

def decidir(inst: Instalacion, falla: date, causa: str) -> Decision:
    familia = causa.split("-")[0]
    if familia == "EQUIPO":
        if dentro_del_plazo(inst.cierre, falla, PLAZO_EQUIPO):
            return Decision("equipo", "fabricante")
        return Decision("ninguna", "operador")
    if familia == "INST":
        if dentro_del_plazo(inst.cierre, falla, PLAZO_MANO_DE_OBRA):
            quien = "operador" if inst.empresa == "propio" else inst.empresa
            return Decision("mano de obra", quien)
        return Decision("ninguna", "operador")
    if familia == "CASA":
        return Decision("ninguna", "cliente (lo decide el CRM)")
    return Decision("ninguna", "operador")    # RED y SIN-FALLA
```

Segundo archivo, `test_garantia.py`:

```
from datetime import date, timedelta

from garantia import Instalacion, decidir

CDV = Instalacion(cierre=date(2026, 3, 21), empresa="Cuadrillas del Valle", serial="EJMP0005B53B")
PROPIO = Instalacion(cierre=date(2026, 3, 21), empresa="propio", serial="EJMP0009B433")

def test_conector_a_los_20_dias_lo_paga_el_contratista():
    d = decidir(CDV, date(2026, 4, 10), "INST-CONECTOR-SUCIO")
    assert (d.garantia, d.cargo) == ("mano de obra", "Cuadrillas del Valle")

def test_el_dia_30_todavia_cubre():
    d = decidir(CDV, CDV.cierre + timedelta(days=30), "INST-ACOMETIDA-MAL-FIJADA")
    assert d.garantia == "mano de obra"

def test_el_dia_31_ya_no_cubre():
    d = decidir(CDV, CDV.cierre + timedelta(days=31), "INST-ACOMETIDA-MAL-FIJADA")
    assert (d.garantia, d.cargo) == ("ninguna", "operador")

def test_tecnico_propio_lo_paga_el_operador():
    d = decidir(PROPIO, date(2026, 4, 10), "INST-CONECTOR-SUCIO")
    assert (d.garantia, d.cargo) == ("mano de obra", "operador")

def test_ont_con_18_meses_ya_no_la_cubre_el_fabricante():
    vieja = Instalacion(cierre=date(2025, 4, 2), empresa="propio", serial="EJMP0001C3F7")
    d = decidir(vieja, date(2026, 10, 5), "EQUIPO-ONT-FALLA")   # 551 días instalada
    assert (d.garantia, d.cargo) == ("ninguna", "operador")

def test_dia_365_y_366_del_equipo():
    assert decidir(CDV, CDV.cierre + timedelta(days=365), "EQUIPO-ONT-ALIMENTACION").cargo == "fabricante"
    assert decidir(CDV, CDV.cierre + timedelta(days=366), "EQUIPO-ONT-ALIMENTACION").cargo == "operador"

def test_dano_del_cliente_no_es_garantia():
    d = decidir(CDV, date(2026, 6, 2), "CASA-LATIGUILLO-DANADO")
    assert d.garantia == "ninguna" and d.cargo.startswith("cliente")

def test_sin_falla_encontrada_lo_absorbe_el_operador():
    assert decidir(CDV, date(2026, 4, 1), "SIN-FALLA").cargo == "operador"

def test_una_falla_antes_del_cierre_no_es_garantia():
    assert decidir(CDV, date(2026, 3, 20), "INST-CONECTOR-SUCIO").garantia == "ninguna"
```

1. Corre `python -m pytest -q` y confirma que pasan las nueve pruebas.
2. Cambia en `dentro_del_plazo` el `<=` por `<` y vuelve a correr las pruebas.
3. Agrega una prueba para la ONT del barrio vecino, instalada el 2 de abril de 2025: una falla `EQUIPO-ONT-FALLA` el 2 de abril de 2026 y otra el 3 de abril de 2026.
4. Corre la solución del curso desde la carpeta `fsm-ejemplo`, que aplica las mismas reglas a las reparaciones de noviembre de Las Acacias:

```
python -m pytest cap12 -v
python -m cap12.garantias
```

**Qué observar:** con `<=`, el día 30 está cubierto y el 31 no; con `<`, fallan las pruebas del día 30 y del día 365, y nada más cambia. Ese único carácter es la diferencia entre lo que firmó el contrato y lo que hace el sistema, y una prueba con el día exacto es la única forma de verlo antes de que lo vea el contratista. En el paso 3, la ONT del barrio vecino queda fuera por un día: el 2 de abril de 2026 es el día 365 y todavía estaba cubierta; el 3 ya no. En el paso 4, siete reparaciones de noviembre por causas de instalación llegan los días 31 y 32: por uno o dos días, las paga Fibra Ejemplo y no el contratista. Y 29 órdenes abiertas como reparación común tenían, según la regla del equipo, que reclamarse al fabricante: sin las reglas escritas, el operador las habría pagado.

## La orden de garantía

Cuando el FSM detecta una posible garantía, la orden de reparación cambia de tipo: pasa a ser una **orden de garantía** (*warranty work order*). El trabajo en la casa es el mismo (el capítulo [Tipos de orden](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html) lo dice así: el mismo trabajo, otro dueño del costo), pero cambian cuatro cosas:

- **La prioridad.** Una falla que el cliente no causó y que vuelve a los pocos días de instalar es la peor experiencia posible. Fibra Ejemplo le da a la garantía la misma prioridad que a un cliente sin servicio por avería, y la agenda en la primera ventana libre (capítulo [Agenda y capacidad](https://aaramirez.github.io/gestion-de-servicio-en-campo/04-agenda-y-capacidad.html)).
- **El costo para el cliente es cero.** Ninguna garantía se le cobra al cliente, y la orden lleva esa marca para que nadie la facture por error.
- **El vínculo con la orden original.** La orden de garantía apunta a la instalación que la originó. Ese vínculo es el que usan después la reincidencia (capítulo [Reincidencias](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html)) y la liquidación del contratista (capítulo [Causa raíz y contratistas](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html)).
- **El cargo al responsable.** Al cerrar, con la garantía confirmada, el FSM genera un cargo: a Cuadrillas del Valle en su liquidación, al fabricante a través del RMA, o a ninguno si la absorbe el operador.

Hay una trampa que conviene ver de frente: **quien repara una garantía de otro tiene un incentivo para culpar al instalador**, y el instalador, para culpar al cliente. Por eso la orden de garantía pide más evidencia que una reparación común: la foto del conector o de la acometida antes de rehacerla, la medición en la roseta antes y después, y la foto del equipo con su etiqueta. Con esa evidencia, el contratista puede revisar el cargo y, si no está de acuerdo, **disputarlo**: la orden queda marcada, Leonor revisa las fotos y decide. El capítulo [Auditoría de calidad](https://aaramirez.github.io/gestion-de-servicio-en-campo/11-auditoria-de-calidad.html) cuenta cómo se revisan esas fotos.

*Diagrama: **Una orden de garantía de punta a punta.** Cinco participantes: el CRM, el FSM, la app de Raúl, el contratista y el ERP; el tiempo corre hacia abajo. ① La clienta de la casa 333 reclama y el CRM crea el caso y pide una visita. ② El FSM busca la orden original, ve que tiene 20 días y que la hizo Cuadrillas del Valle, y crea una orden de garantía con prioridad alta y costo cero para el cliente. ③ El FSM avisa al contratista: «posible garantía de su instalación». ④ Raúl repara, fotografía el conector y cierra con `INST-CONECTOR-SUCIO`. ⑤ El FSM confirma la garantía y avisa al CRM que el servicio volvió. ⑥ El FSM agrega el cargo a la liquidación de Cuadrillas del Valle. ⑦ A fin de mes, la liquidación viaja al ERP, que descuenta el cargo de la factura del contratista. A la derecha, las tres fases: abrir como posible garantía, reparar con evidencia y cargar al responsable.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-diagrama-3))

## El RMA: devolver el equipo fallado al fabricante

Cuando la garantía es del equipo, falta la segunda mitad: que el fabricante reponga la ONT. El proceso se llama **RMA** (*Return Merchandise Authorization*, autorización de devolución de mercadería), porque empieza con un permiso: el fabricante no acepta cajas que lleguen sin aviso. Tiene seis pasos.

1. **Se junta el lote.** Las ONT que fallaron en garantía vuelven de las casas como cualquier equipo retirado (capítulo [Inventario en campo](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)) y pasan por el taller, que confirma la falla. No se mandan de a una: se acumulan hasta armar un **lote de devolución** por fabricante, una vez por mes o cuando se llega a una cantidad.
2. **Se pide la autorización.** El operador manda al fabricante la lista de series con la falla de cada una. El fabricante revisa que estén en plazo y responde con un **número de RMA**, que identifica el envío.
3. **Se envía.** Las ONT viajan con el número de RMA en la caja y en la guía. En el inventario, cada serie pasa a la ubicación «con el fabricante», con el número de RMA como documento.
4. **El fabricante prueba.** Algunas ONT fallan de verdad; otras no tienen nada. A estas últimas se les dice **sin falla encontrada** (*No Fault Found*, NFF): el fabricante las devuelve y, según el contrato, cobra la prueba.
5. **El fabricante repone.** Por cada falla confirmada manda una ONT nueva o reparada, o da un **crédito** (*credit note*) para la próxima compra. Las series nuevas entran a la bodega como cualquier recepción.
6. **Se cierra el RMA.** Cuando vuelven todas las series (reemplazadas, devueltas sin falla o rechazadas por estar fuera de plazo), el RMA se cierra y el ERP registra el crédito o el costo.

Dos variantes cambian mucho los números. En el **reemplazo anticipado** (*advance replacement*), el fabricante manda los reemplazos apenas recibe la autorización, sin esperar a probar las fallas; cuesta más, pero el operador no tiene que comprar ONT de más para cubrir el hueco. Y la falla al instalar, la ONT que no enciende en la primera visita, se llama **DOA** (*Dead On Arrival*, muerta al llegar): los contratos suelen tratarla aparte, con reemplazo inmediato y sin discusión.

*Diagrama: **El viaje de una ONT fallada, en días.** Una línea de tiempo horizontal con siete tramos de colores, de la casa del cliente al fabricante y de vuelta a la bodega: por devolver en la camioneta (5 días), prueba en el taller (3), espera hasta que se arma el lote mensual (15 en promedio), tránsito al fabricante (7), prueba y reemplazo del fabricante (45), tránsito de vuelta (7) y recepción en bodega. Total: unos 82 días. Debajo, la misma línea con reemplazo anticipado: el tramo del fabricante se salta y el total baja a unos 37 días. Abajo a la derecha, la cuenta del stock inmovilizado: 20 ONT falladas por mes por 82 días son unas 55 ONT que siempre están en algún punto del viaje.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-diagrama-4))

¿Por qué importan tanto los días? Por una cuenta sencilla que se conoce como la **ley de Little** (*Little's law*): las unidades que hay en un proceso son las que entran por unidad de tiempo multiplicadas por el tiempo que pasa cada una adentro. Si a Fibra Ejemplo le fallan 20 ONT en garantía por mes y cada una tarda 82 días en volver como reemplazo, en todo momento hay unas 55 ONT en el viaje. Son 55 ONT que el operador tuvo que comprar de más para que las camionetas no se queden sin equipos. Mira qué pasa al mover cada tramo.

> **Laboratorio interactivo: El viaje del RMA**
>
> Mueve cuántas ONT fallan por mes en garantía, cada cuánto se arma el lote, cuántos días tarda el fabricante y qué parte vuelve sin falla encontrada. Activa el reemplazo anticipado. Mira cuánto dura el viaje, cuántas ONT quedan inmovilizadas en todo momento y cuánto dinero representan.
>
> Valores de ejemplo: 5 días en la camioneta, 3 en el taller, 7 de tránsito de ida y 7 de vuelta, ONT nueva US$ 40, prueba sin falla encontrada US$ 6 por equipo. Sin la prueba del taller, el doble de equipos vuelve sin falla.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html#12-lab-2

En el FSM, el RMA es sobre todo un **estado del serial**: «en RMA, con el fabricante, número tal». Lo que el FSM tiene que garantizar es que ninguna serie se pierda en el camino y que la que vuelve como reemplazo entre al stock con su serie nueva, sin heredar la historia de la vieja. El seguimiento del envío, el crédito y la conciliación con la factura del fabricante son del ERP.

> **Un caso real.** Un operador FTTH de la región notó que su stock de ONT nuevas se acababa antes de lo previsto aunque las instalaciones no crecían. Al revisar, encontró varios cientos de equipos en «devolución al fabricante» desde hacía meses: los lotes se armaban cuando alguien se acordaba, y algunos esperaban en la bodega la autorización que nadie había pedido. Además, casi un tercio de las ONT devueltas volvía como «sin falla encontrada», con un cargo por la prueba. Hizo dos cambios: el lote se arma solo cada quince días, con la solicitud de autorización automática, y ninguna ONT entra al lote sin pasar antes la prueba del taller. El stock inmovilizado bajó a menos de la mitad, y los cargos por equipos sin falla casi desaparecieron.

## La decisión ante el cliente y el registro contable

Dos partes de la garantía no son del FSM, y aquí solo se nombran.

**La decisión ante el cliente es del CRM.** Si la causa fue un daño del cliente, cobrarle o no el latiguillo, el equipo o la visita es una decisión comercial que depende de su historia, de su plan y de la política del operador. Cuando la luz roja de Carmen resultó ser el latiguillo pisado bajo el sillón, el FSM cerró con `CASA-LATIGUILLO-DANADO` y el CRM decidió no cobrarle: era una clienta con un año sin reclamos y un latiguillo cuesta menos que la llamada. Esa conversación y sus reglas están en [Sistemas CRM](https://aaramirez.github.io/sistemas-crm/temario.html).

**El registro contable del reclamo es del ERP.** El crédito del fabricante, el descuento en la factura del contratista y el costo de las garantías que absorbe el operador son asientos contables, y muchas empresas guardan además una **provisión de garantías** (*warranty provision*), un monto reservado para las que van a llegar. Todo eso se cuenta en [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html). El FSM le entrega los datos: qué orden, qué serie, qué causa y a quién se cargó.

> **En la práctica.** Las garantías se pierden por datos, no por discusiones. Un serial mal registrado hace que se reclame la ONT equivocada; una fecha de cierre que se cambió a mano mueve el reloj de la mano de obra; un código de causa genérico no deja decidir. Antes de discutir con un contratista o un fabricante, conviene revisar que la orden original tenga los cuatro datos bien puestos. Y para la operación diaria hay un indicador simple que vale la pena mirar cada mes: qué parte de las reparaciones de los primeros 30 días terminó como garantía confirmada. Si es muy baja, o se instala muy bien o alguien está eligiendo causas que no la disparan.

La regla con la que termina este capítulo es la de la tabla: **la garantía se decide con los datos de la orden original (serial, fecha, técnico y causa); sin ellos, siempre paga el operador.**

### Pruébate

- **¿Qué diferencia hay entre la garantía del equipo y la de la mano de obra?**
  Respuesta: La del equipo la da el fabricante y cubre fallas del aparato; la de la mano de obra la da quien hizo el trabajo y cubre lo que quedó mal instalado. Tienen relojes distintos: en Fibra Ejemplo, 365 días y 30 días, los dos contados desde el cierre de la instalación.
- **Si un contrato cuenta la garantía del equipo desde la entrega del lote y no desde la instalación, ¿qué pasa con una ONT que pasó ocho meses en la bodega?**
  Respuesta: Que ya gastó ocho meses de garantía antes de instalarse: con un plazo de doce meses, en la casa le quedan solo cuatro.
- **Cuadrillas del Valle instaló una casa y a los 25 días falla la acometida mal fijada. ¿Quién paga la visita y qué paga el cliente?**
  Respuesta: La paga Cuadrillas del Valle, porque es garantía de mano de obra dentro de los 30 días. El cliente no paga nada.
- **¿Qué cuatro datos usa el FSM para decidir la garantía?**
  Respuesta: La fecha de cierre de la instalación, el serial instalado (que dice qué equipo y de qué fabricante), quién hizo la instalación y el código de causa de la orden nueva.
- **¿Qué significa NFF en un RMA y por qué conviene probar antes de devolver?**
  Respuesta: *No Fault Found*, sin falla encontrada: el fabricante no encuentra la falla y suele cobrar la prueba. Probar en el taller antes de armar el lote evita esos cargos y devuelve al stock equipos que sirven.
- **Fallan 30 ONT por mes en garantía y el viaje completo del RMA dura 60 días. ¿Cuántas ONT hay inmovilizadas en promedio?**
  Respuesta: Unas 60 (30 por mes × 2 meses), por la ley de Little.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué dice la ley de protección al consumidor de tu país sobre la garantía mínima de un equipo, y aplica a un equipo entregado en comodato?
   Pista: busca «garantía legal mínima» junto con el nombre de tu país.
2. ¿Qué son los Incoterms y cuál suele usarse en un envío de RMA al exterior?
   Pista: busca «Incoterms 2020 DAP EXW».
3. ¿Qué es el MTBF de un equipo y cómo lo usa un fabricante para fijar el plazo de garantía?
   Pista: busca «MTBF tiempo medio entre fallas garantía».
4. ¿Cómo se calcula una provisión contable de garantías según las normas NIIF?
   Pista: busca «NIC 37 provisión garantías».
5. ¿Qué es la curva de la bañera en confiabilidad y por qué explica que haya tantas fallas al instalar (DOA)?
   Pista: busca «curva de la bañera mortalidad infantil».

### Para saber más

- [ONT, cap. 12: «La vida de una ONT»](https://aaramirez.github.io/ont/12-ciclo-de-vida-de-la-ont.html) · lectura
- [Documentación de pytest (inglés)](https://docs.pytest.org/en/stable/) · referencia
- [Ley de Little (Wikipedia, inglés)](https://en.wikipedia.org/wiki/Little%27s_law) · lectura
- [OSS, cap. 9: «La fuerza de trabajo en campo»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura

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

---

# Indicadores: SLA, primera visita, productividad y costo por orden

*Un FSM guarda la hora de cada cambio de estado de cada orden. Con eso se calculan los pocos números que dicen si el servicio en campo funciona: cuánto se tarda contra lo prometido, si se llega a la hora, si se resuelve a la primera, cuánto rinde cada técnico, cuánto cuesta cada orden y cuánto trabajo espera. Este capítulo los define uno por uno y enseña a leerlos de a pares, porque cada uno miente si se mira solo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html.

Fernando, el gerente de tecnología de Fibra Ejemplo, tiene diez minutos en la reunión mensual para contar cómo le fue al trabajo de campo. Leonor le preparó un tablero con cuarenta números. Fernando lo mira y le pregunta lo único que le importa: «¿Estamos mejor o peor que el mes pasado, y dónde?».

Leonor no puede contestar con cuarenta números. Tiene que elegir unos pocos que digan lo esencial, que se calculen siempre igual y que no se puedan mejorar a costa de empeorar otra cosa sin que se note. Este capítulo trata de esa elección: qué indicadores tiene un servicio en campo, de qué datos del **FSM** (*Field Service Management*, gestión del servicio en campo), el sistema que organiza el trabajo de los técnicos, sale cada uno, qué trampas tiene cada cálculo y por qué se leen siempre de a pares.

> **Imagínalo así.** El tablero de un auto no muestra cien luces. Muestra la velocidad, el combustible, la temperatura del motor y, si algo anda mal, una luz que se enciende. Con eso el conductor decide. Y ningún número se lee solo: ir rápido está bien si el motor no se recalienta; gastar poco combustible está bien si llegas a tiempo. Un tablero de campo es igual: pocos indicadores, cada uno con su contrapeso, y una luz cuando algo se sale de lo normal.

## De dónde salen los números: la historia de cada orden

Todos los indicadores de este capítulo salen de dos tablas del FSM. La de **órdenes de trabajo** (*work orders*) dice qué es cada una: tipo, casa, técnico, ventana de cita, prioridad, código de cierre y de causa. La de **eventos** (*events*) guarda cada cambio de estado con su hora exacta: creada, agendada, asignada, en camino, en sitio, completada, fallida o cancelada, como los define el [capítulo 3](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html).

Un **indicador clave** (*key performance indicator*, **KPI**) es casi siempre una resta entre dos de esas horas o una proporción entre dos conteos de órdenes. Cuánto tardó una reparación es la hora de «completada» menos la de «creada». Si se llegó a la hora es comparar la hora de «en sitio» con la ventana. Por eso un FSM que guarda solo el último estado, y no la historia, no puede calcular casi ningún indicador: la historia de eventos del [capítulo 17](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html) no es un lujo técnico sino la materia prima del tablero.

*Diagrama: **Los relojes de una orden de reparación.** Una línea de tiempo horizontal con los eventos de una reparación de Las Acacias: creada el lunes a las 9:10, agendada a las 9:25 con ventana de 14:00 a 17:00, asignada, en camino a las 14:20, en sitio a las 14:45 y completada a las 15:40. Debajo, cinco barras que miden tramos distintos de la misma historia: el tiempo de reparación contra el SLA (de creada a completada, 6 h 30 min), el cumplimiento de cita (si «en sitio» cae dentro de la ventana), el tiempo en sitio (55 min), el traslado (25 min) y la espera del cliente hasta la cita. A la derecha, el indicador al que alimenta cada barra.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-1))

## Tiempos: de la venta a la instalación y del reclamo a la reparación, contra el SLA comprometido

Los dos tiempos que más importan al cliente son cuánto tarda en tener el servicio después de comprarlo y cuánto tarda en recuperarlo después de reclamar.

**Tiempo de instalación** (*time to install*). Desde que se crea la orden de instalación (cuando el pedido comercial ya pasó la factibilidad y el **OSS** (*Operations Support Systems*, sistemas de soporte de la operación) generó la tarea de campo) hasta que la instalación se completa. Hay quien lo mide desde la venta: es más honesto con el cliente, pero mezcla demoras que no son de campo, como la factibilidad o la aprobación de crédito.

**Tiempo de reparación** (*time to repair*, **TTR**). Desde que se crea la orden de reparación hasta que se completa como resuelta. Antes de llegar al FSM, el reclamo pasó por el **CRM** (*Customer Relationship Management*, gestión de la relación con el cliente) o por el **NMS** (*Network Management System*, sistema de gestión de red).

Cada uno se compara con un **SLA** (*Service Level Agreement*, acuerdo de nivel de servicio), el plazo comprometido: por ejemplo, instalar en 5 días hábiles y reparar en 24 horas para residenciales, y en 8 o 4 horas para clientes empresa como la Farmacia Las Acacias o el Colegio Los Álamos. El SLA de disponibilidad del servicio de red, con sus porcentajes de minutos caídos al mes, es otro acuerdo y vive en el OSS (lo explica el curso [OSS](https://aaramirez.github.io/oss/10-gestion-de-servicio.html)); aquí se trata el plazo de la visita.

El indicador que se publica no es el promedio, sino el **cumplimiento del SLA**: qué porcentaje de las órdenes se completó dentro del plazo. Un promedio de 20 horas puede esconder que la mitad de las reparaciones tardó 4 horas y la otra mitad, 36: el cliente que esperó 36 no se consuela con el promedio.

### Horas hábiles u horas corridas

Hay una decisión que cambia todos los tiempos: si el reloj corre todo el día, todos los días (**horas corridas**, *calendar hours*), o solo en el horario de trabajo (**horas hábiles**, *business hours*). Una reparación reclamada el viernes a las 17:00 y resuelta el lunes a las 10:00 tardó 65 horas corridas. Si el horario de campo es de lunes a sábado, de 8:00 a 18:00, tardó 1 hora del viernes, 10 del sábado y 2 del lunes: 13 horas hábiles.

Ninguna de las dos es la correcta: depende de lo que se prometió. Si el contrato dice «24 horas» y el cliente entiende un día de reloj, medir en horas hábiles hace que el tablero diga «cumplido» mientras el cliente lleva tres días sin Internet. Si el operador no trabaja los domingos y lo dice, medir en corridas castiga a los técnicos por un horario que no eligieron. Lo importante es **escribir cuál se usa, con qué calendario y qué feriados**, y no mezclar: un SLA en horas hábiles se mide en horas hábiles.

*Diagrama: **La misma reparación en dos relojes.** Una semana dibujada como una franja de días, de viernes a lunes, con el horario de campo (lunes a sábado, de 8:00 a 18:00) sombreado. La reparación se crea el viernes a las 17:00 y se completa el lunes a las 10:00. Arriba, el reloj de horas corridas avanza sin parar: 65 horas. Abajo, el reloj de horas hábiles solo avanza en lo sombreado: 1 hora el viernes, 10 el sábado, 0 el domingo y 2 el lunes, 13 horas. A la derecha, el SLA de 24 horas: con el reloj corrido está incumplido; con el hábil, cumplido.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-2))

### Práctica (en la terminal): Calcula los indicadores de noviembre en horas hábiles y corridas

Con el código de ejemplo del curso vas a calcular los indicadores de noviembre en Las Acacias a partir de las órdenes y su historia de eventos, con los dos relojes, y a guardar un tablero simple como página web. Necesitas Python 3.11 o más nuevo y el proyecto `fsm-ejemplo` instalado como dice su `README.md`. Los comandos van desde la carpeta `fsm-ejemplo`, con el entorno virtual activado.

```
python -m cap15.indicadores
python -m cap15.indicadores --html tablero.html
```

El script toma las órdenes completadas en noviembre, busca en `eventos.csv` la hora de «en camino», «en sitio» y «completada» de cada una y calcula los tiempos con los dos relojes: horas corridas y horas hábiles de lunes a sábado, de 8:00 a 18:00. El SLA es el mismo número en los dos: 120 horas para instalar y 24 para reparar. Las horas hábiles se cuentan día por día:

```
def horas_habiles(a, b):
    total, dia = 0.0, a.date()
    while dia <= b.date():
        if dia.weekday() < 6:                      # lunes a sábado
            s = max(a, datetime.combine(dia, time(8)))
            e = min(b, datetime.combine(dia, time(18)))
            if e > s:
                total += (e - s).total_seconds() / 3600
        dia += timedelta(days=1)
    return total
```

1. Mira la tabla de tiempos: para instalación y reparación, la mediana y el porcentaje dentro del SLA con cada reloj.
2. Lee los indicadores del mes: cumplimiento de cita, primera visita, visitas fallidas y costo medio.
3. Compara la productividad por técnico (órdenes por día y porcentaje de tiempo productivo) y el backlog al final de cada semana.
4. Abre `tablero.html` en el navegador y compara las dos zonas.

**Qué observar:** el indicador que más cambia es el SLA de reparación: 61,9 % dentro de las 24 horas corridas y 97,7 % dentro de las 24 horas hábiles, sobre las mismas 176 reparaciones; el de instalación va del 74,7 al 100 %. El mismo trabajo «cumple» o «no cumple» según el reloj que diga el contrato. El cumplimiento de cita es del 92,8 % y la resolución en la primera visita, del 93,0 %. En el tablero por zona aparece el contrapeso: `ACA-2` tiene la reincidencia a 30 días más alta (34,1 % contra 4,9 % en `ACA-1`) y también el peor SLA de reparación en horas corridas (58,9 % contra 67,2 %): ahí vuelven las casas de la caja con humedad y de los conectores sucios. Los costos son de ejemplo, inventados para el curso.

## Cumplimiento de cita: llegar dentro de la ventana

El **cumplimiento de cita** (*on-time arrival*, llegada a tiempo) es el porcentaje de visitas en las que el técnico llegó dentro de la ventana prometida al cliente. Se calcula con la hora del evento «en sitio», que la app del [capítulo 7](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html) registra con la ubicación del teléfono, y la ventana de la orden: si la ventana era de 14:00 a 17:00 y el técnico marcó «en sitio» a las 14:45, cumplió.

Tres decisiones cambian el número:

- **Qué ventana**: la que se le prometió al cliente al agendar o la última reprogramada. Si el operador reprogramó la cita del cliente por su cuenta y después llegó a tiempo a la nueva, ¿cumplió? Lo honesto es medir las dos: puntualidad sobre la cita vigente y porcentaje de citas reprogramadas por el operador.
- **Qué pasa con las visitas fallidas**: si el técnico no llegó nunca, la cita está incumplida, aunque no haya evento «en sitio». Un cálculo que solo mira las órdenes con «en sitio» se olvida justamente de las peores.
- **Tolerancia**: algunos operadores aceptan unos minutos de gracia. Si se usa, se escribe.

El cumplimiento de cita depende más del despacho y de las rutas (capítulos [5](https://aaramirez.github.io/gestion-de-servicio-en-campo/05-asignacion-y-despacho.html) y [6](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html)) que de la velocidad del técnico: una ruta mal armada hace llegar tarde a cualquiera. Por eso se corta por despachador y por zona, no solo por técnico.

## Resolución en la primera visita y su relación con la reincidencia

La **resolución en la primera visita** (*first-time fix rate*, **FTF**) es el porcentaje de órdenes que se resolvieron en la primera visita, sin necesidad de volver. En las instalaciones se le dice también **instalación al primer intento** (*first-time right*, **FTR**), como en el capítulo de fuerza de campo del curso OSS. Lo bajan las visitas que terminan en «cliente ausente», «falta material», «hace falta otra cuadrilla» o «pendiente».

Su pariente cercano es la reincidencia del [capítulo 13](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html), y conviene no confundirlos:

- La **primera visita** mira **dentro** de la orden: ¿se resolvió en la primera ida, o la misma orden necesitó dos visitas?
- La **reincidencia** mira **después** de la orden: la orden se cerró como resuelta, pero a los pocos días hizo falta otra.

Juntos cuentan la historia completa. Un FTF alto con reincidencia alta es el peor caso escondido: el técnico cierra todo a la primera, pero cierra cosas que no quedaron bien. Un FTF bajo con reincidencia baja es un técnico prolijo al que le falta material o al que le dan órdenes que no se pueden resolver en una visita. Por eso una medida que combina las dos es útil: **resuelto y sostenido**, el porcentaje de órdenes resueltas en la primera visita que además no reincidieron en la ventana.

## Productividad: órdenes por técnico y por día, tiempo productivo frente a traslados

La **productividad** (*productivity*) más simple es **órdenes completadas por técnico por día**. Es fácil de entender y fácil de engañar: una instalación de dos horas y un retiro de veinte minutos cuentan igual. Por eso se usa una versión ponderada: cada tipo de orden vale su duración estándar (por ejemplo, una instalación vale 1,0, una reparación 0,6 y un retiro 0,3), y la productividad es la suma de puntos por técnico por día.

La otra mirada es cómo se reparte la jornada. Con los eventos se puede separar:

- **Tiempo en sitio** (*wrench time*, tiempo de herramienta): de «en sitio» a «completada». Es el tiempo en que se trabaja para el cliente.
- **Traslado** (*travel time*): de «en camino» a «en sitio».
- **El resto**: carga de la camioneta, almuerzo, esperas, trámites.

La **utilización** (*utilization*) es el tiempo en sitio dividido por el tiempo de turno. En el trabajo de campo, una utilización del 50 al 60 % es normal: la calle obliga a manejar. Si un técnico tiene 30 %, mira sus rutas antes que a él; si tiene 85 %, mira si está saltándose pasos.

## Costo por orden: mano de obra, traslado, materiales y visitas fallidas

El **costo por orden** (*cost per work order*) suma lo que cuesta completar una orden y lo divide entre las órdenes completadas. Tiene cuatro componentes:

- **Mano de obra**: las horas del técnico propio por su costo por hora, o el baremo del contratista del [capítulo 14](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html).
- **Traslado**: los kilómetros de la camioneta, el combustible y el tiempo de manejo.
- **Materiales**: el cable, los conectores, la roseta; el equipo con serial se cuenta aparte, porque es un activo que vuelve (capítulo [9](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)).
- **Visitas fallidas y repetidas**: cada visita que no resolvió y cada reincidencia es mano de obra y traslado que se gastó sin completar nada. Este componente se esconde si se divide solo entre las órdenes completadas y no se muestra aparte.

El cuarto componente es el que conecta el costo con la calidad: una reincidencia del 10 % no solo molesta al cliente, sino que encarece en un 10 % cada reparación. Los costos de cada concepto (sueldos, combustible, materiales, pagos a contratistas) viven en el **ERP** (*Enterprise Resource Planning*, planificación de recursos de la empresa), a fondo en [Sistemas ERP](https://aaramirez.github.io/sistemas-erp/temario.html); el FSM pone las cantidades: horas, kilómetros, materiales y visitas.

*Diagrama: **De qué está hecho el costo de una orden.** Tres barras apiladas horizontales, una por tipo de orden (instalación, reparación y retiro), cada una dividida en mano de obra, traslado, materiales y visitas fallidas o repetidas. La instalación es la barra más larga y la de más materiales; en la reparación pesa más la parte de visitas fallidas y repetidas; en el retiro, el traslado es casi la mitad. A la derecha, el costo total de cada una con valores de ejemplo y, debajo, qué pasa con la barra de reparación si la reincidencia baja del 12 al 6 %.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-3))

## Backlog: las órdenes que esperan, su edad y su tendencia

El **backlog** (cartera pendiente, *backlog*) son las órdenes abiertas que todavía no se completaron: creadas, agendadas o asignadas, pero no cerradas. Es el indicador que avisa antes que los demás, porque los tiempos y el SLA solo se calculan cuando la orden se cierra, mientras que el backlog crece hoy.

Se mira de tres maneras:

- **El tamaño**: cuántas órdenes hay abiertas, por tipo y por zona.
- **La edad** (*aging*): cuánto lleva abierta cada una, en tramos (menos de un día, de 1 a 3, de 3 a 5, más de 5). Las órdenes más viejas que el SLA ya están incumplidas, aunque todavía no se hayan cerrado.
- **La tendencia**: si cada día entran más órdenes de las que se completan, el backlog crece; si entran menos, se achica.

La cuenta es la de una bañera. Cada día, el backlog de mañana es el de hoy más las órdenes que entran menos las que se completan. Si la demanda es de 30 órdenes por día y la capacidad de 28, el backlog crece dos órdenes por día, y con él la espera de cada cliente nuevo. Lo engañoso es que el desfase es pequeño todos los días y enorme al cabo de un mes: dos órdenes por día son sesenta órdenes, más de dos días de trabajo de todo el equipo, acumulados en la cola.

*Diagrama: **El backlog es una bañera.** A la izquierda, una canilla que abre la demanda diaria (órdenes nuevas que entran); a la derecha, un desagüe que es la capacidad (órdenes que se completan). El agua en la bañera es el backlog, dividida en franjas de edad: abajo, las órdenes más viejas (más de 5 días, ya fuera del SLA de instalación); arriba, las de hoy. Una regla al costado marca el nivel a partir del cual las órdenes nuevas ya no se pueden cumplir dentro del SLA. Debajo, la cuenta: backlog de mañana = backlog de hoy + entradas − salidas.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-4))

Mueve la demanda y la capacidad, y mira cuánto tarda el backlog en salirse del SLA y, lo que suele sorprender más, cuánto tarda en volver.

> **Laboratorio interactivo: El backlog crece**
>
> Mueve la demanda diaria de órdenes de Las Acacias, la capacidad de los técnicos y el día en que llega un pico (por ejemplo, una campaña de ventas o una tormenta). Mira el backlog día por día, la edad de las órdenes y cuántos días tarda en salirse del SLA y en volver a la normalidad cuando la capacidad sube.
>
> Sesenta días de órdenes de instalación de Las Acacias con un SLA de 5 días. Se atiende primero la orden más vieja. Empieza con dos días de trabajo en la cola. Los números son de ejemplo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-lab-1

## Indicadores que se contradicen: más órdenes por día y más reincidencias

Cada indicador de este capítulo se puede mejorar a costa de otro. Es la razón por la que ninguno se publica solo.

- **Más órdenes por día, más reincidencias.** Apurar las instalaciones sube la productividad este mes y la reincidencia el mes que viene.
- **Mejor SLA, peor reincidencia.** Cerrar rápido una reparación sin encontrar la causa cumple el plazo y vuelve a la semana.
- **Mejor cumplimiento de cita, menos citas.** Ofrecer ventanas de toda la mañana sube la puntualidad y baja la satisfacción.
- **Menor costo, peor calidad.** Recortar materiales o tiempo en sitio baja el costo y sube la reincidencia, que a su vez sube el costo, más tarde.
- **Backlog chico, órdenes canceladas.** Un backlog que se achica porque se cancelan órdenes viejas no es un backlog sano.

La solución no es un indicador perfecto sino **pares de contrapeso** (*counterbalancing metrics*): cada indicador de velocidad se publica junto a uno de calidad, cada uno de productividad junto a uno de resultado. Los pares más usados son:

| Indicador | Contrapeso | Lo que el par detecta |
|---|---|---|
| Cumplimiento del SLA de reparación | Reincidencia de reparación | Cierres rápidos que no aguantan |
| Órdenes por técnico por día | Falla temprana de instalación y puntaje de auditoría | Instalaciones apuradas |
| Costo por orden | Satisfacción del cliente y reincidencia | Ahorro que se paga después |
| Cumplimiento de cita | Ancho de ventana y reprogramaciones del operador | Puntualidad comprada con promesas vagas |
| Tamaño del backlog | Órdenes canceladas y edad de las abiertas | Cola que baja por cancelación |

*Diagrama: **Cada indicador con su contrapeso.** Cinco balanzas, tres arriba y dos abajo. En cada una, a la izquierda, un indicador de velocidad, volumen o costo; a la derecha, su contrapeso de calidad o resultado: SLA con reincidencia, órdenes por día con falla temprana, costo con satisfacción, cumplimiento de cita con ancho de ventana, backlog con órdenes canceladas. Debajo de cada balanza, la trampa que el par detecta. La de arriba a la derecha está inclinada: una zona que bajó el costo y subió la reincidencia.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-diagrama-5))

Con los pares a la vista, el tablero se vuelve una herramienta para encontrar problemas y no para premiar números. En el laboratorio que sigue hay una zona que cumple el SLA mejor que todas. Busca a qué costo.

> **Laboratorio interactivo: Tablero de campo**
>
> Los indicadores de un mes de Fibra Ejemplo por zona y por contratista: cumplimiento del SLA, cumplimiento de cita, resolución en la primera visita, reincidencia, órdenes por técnico por día y costo por orden. Cambia el corte, ordena por cada columna y enciende los contrapesos. Encuentra la zona que cumple el SLA a costa de la reincidencia.
>
> Haz clic en el título de una columna para ordenar. Metas de ejemplo: SLA de reparación de 24 horas en el 90 % de las órdenes, cita cumplida en el 90 %, resolución en la primera visita del 85 %, reincidencia a 15 días por debajo del 10 % y costo por orden de hasta US$ 25 (contando visitas fallidas y repetidas). Los números son de ejemplo para las ocho centrales de Fibra Ejemplo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html#15-lab-2

> **Un caso real.** Un operador FTTH de la región premiaba a sus jefes de zona por el cumplimiento del SLA de reparación. Una zona pasó en tres meses del 78 al 96 % y su jefe recibió el premio dos veces. Cuando el área de calidad agregó la reincidencia al mismo tablero, la zona tenía también la reincidencia más alta de la empresa: los técnicos reiniciaban la **ONT** (*Optical Network Terminal*, terminal de red óptica) del cliente, la orden se cerraba en tiempo y el cliente volvía a llamar a los cuatro días. El premio pasó a calcularse con el par: SLA de reparación y reincidencia a 15 días, con un mínimo en cada uno. La zona bajó al 88 % de SLA y su reincidencia se redujo a la mitad; el costo por reparación, contando las vueltas, también bajó.

## Un tablero que se lee en diez minutos

Volvamos a Fernando y sus diez minutos. Leonor rehízo el tablero con una regla: **un indicador por pregunta y su contrapeso al lado.**

1. ¿Cumplimos los plazos? Cumplimiento del SLA de instalación y de reparación, con la reincidencia al lado.
2. ¿Llegamos a la hora? Cumplimiento de cita, con el porcentaje de reprogramaciones del operador.
3. ¿Resolvemos a la primera? Resolución en la primera visita, con «resuelto y sostenido».
4. ¿Rendimos? Órdenes ponderadas por técnico por día y utilización, con la falla temprana de instalación.
5. ¿Cuánto cuesta? Costo por orden, con la parte de visitas fallidas y repetidas.
6. ¿Qué viene? Backlog por edad y su tendencia.

Cada número tiene su definición escrita, el mes anterior al lado y una marca cuando se sale de la meta. Se puede cortar por zona, por contratista y por tipo de orden, y cada celda lleva a la lista de órdenes que la forman, para que la discusión termine en casos concretos y no en opiniones. Las plataformas del mercado, como Salesforce Field Service, ServiceNow Field Service Management o Dynamics 365 Field Service, traen tableros de este estilo; en un FSM propio, con las dos tablas y una herramienta de análisis basta para empezar.

> **En la práctica.** Si trabajas en atención, el backlog por edad te dice qué prometer: si las reparaciones de la zona tienen tres días de cola, no prometas «mañana». Si trabajas en finanzas, pide el costo por orden con las visitas fallidas y repetidas por separado: ahí está el ahorro que no se ve. Si trabajas en despacho, mira el cumplimiento de cita por ruta, no por técnico. Y si alguien te muestra un indicador que mejoró mucho, pregunta por su contrapeso antes de felicitar.

Lo que te llevas: **cada indicador se lee junto a su contrapeso: velocidad con reincidencia, productividad con calidad, costo con satisfacción.**

### Pruébate

- **¿Por qué se publica el porcentaje de órdenes dentro del SLA y no el tiempo promedio?**
  Respuesta: Porque el promedio esconde a los clientes que esperaron mucho: un promedio de 20 horas puede tener la mitad de las reparaciones en 4 horas y la otra mitad en 36, fuera del plazo.
- **Una reparación se reclama el viernes a las 17:00 y se resuelve el lunes a las 10:00, con horario de campo de lunes a sábado de 8:00 a 18:00. ¿Cuánto tardó en horas corridas y en horas hábiles?**
  Respuesta: 65 horas corridas y 13 horas hábiles (1 el viernes, 10 el sábado y 2 el lunes).
- **¿En qué se diferencian la resolución en la primera visita y la reincidencia?**
  Respuesta: La primera visita mira dentro de la orden (si se resolvió sin volver por la misma orden); la reincidencia mira después del cierre (si hizo falta otra orden en los días siguientes).
- **¿Por qué un cálculo de cumplimiento de cita que solo usa el evento «en sitio» está sesgado?**
  Respuesta: Porque deja afuera las visitas en las que el técnico nunca llegó, que son las peores incumplidas.
- **La demanda es de 30 órdenes por día y la capacidad, de 28. ¿Qué pasa con el backlog en un mes de 30 días?**
  Respuesta: Crece dos órdenes por día: unas 60 órdenes más al final del mes, y la espera de cada cliente nuevo aumenta con él.
- **¿Qué contrapeso se publica junto al cumplimiento del SLA de reparación y por qué?**
  Respuesta: La reincidencia de reparación, porque cerrar rápido sin resolver la causa mejora el SLA y hace volver al cliente a los pocos días.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la ley de Little y qué relación establece entre el backlog, la demanda y el tiempo de espera?
   Pista: busca «ley de Little colas».
2. ¿Qué es un percentil 90 y por qué algunos contratos de servicio fijan plazos con percentiles en lugar de promedios?
   Pista: busca «percentil 90 SLA tiempo de respuesta».
3. ¿Qué es un cuadro de mando integral (*balanced scorecard*) y qué perspectivas propone?
   Pista: busca «Kaplan Norton balanced scorecard perspectivas».
4. ¿Cómo se manejan los feriados y las zonas horarias cuando se calculan horas hábiles en un sistema?
   Pista: busca «numpy busday_count holidays» o «calendario laboral zona horaria».
5. ¿Qué es el OEE (eficacia general de los equipos) de la industria y en qué se parece a la utilización de un técnico?
   Pista: busca «OEE disponibilidad rendimiento calidad».

### Para saber más

- [Gestión de servicio y acuerdos de nivel de servicio, capítulo 10 del curso OSS](https://aaramirez.github.io/oss/10-gestion-de-servicio.html) · lectura
- [Fuerza de campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [NumPy: busday_count, días hábiles entre dos fechas (inglés)](https://numpy.org/doc/stable/reference/generated/numpy.busday_count.html) · referencia
- [Indicador clave de rendimiento (Wikipedia en español)](https://es.wikipedia.org/wiki/Indicador_clave_de_rendimiento) · lectura

---

# Integraciones: el FSM entre el CRM, el OSS, el NMS y el ERP

*Ninguna orden de trabajo nace en el FSM y ninguna termina ahí: llega de un caso, de una orden de servicio o de una alarma, y su cierre le sirve al cliente, a la red y a la contabilidad. Este capítulo sigue esos mensajes de ida y vuelta, mira qué pasa cuando una avería masiva cambia el plan del día y explica cómo se calcula y se envía el «va en camino».*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html.

Domingo 1 de noviembre, 3:12 de la madrugada. La tarjeta 5 de la `OLT-NORTE-1`, la que lleva los ocho puertos de Las Acacias, deja de responder. Daniela, en el turno de noche del NOC, ve la alarma en segundos. A las 3:31 entra el primer reclamo de una casa del barrio y, hasta las 8:52, cuando la tarjeta de repuesto levanta, entran treinta. Ese domingo solo trabaja la guardia; las cuadrillas vuelven el lunes, y para el lunes el FSM de Fibra Ejemplo ya tiene dieciséis órdenes agendadas en Las Acacias.

¿Qué tiene que pasar con esas treinta reparaciones? Si cada reclamo se vuelve una visita, el lunes habrá técnicos tocando timbres de casas que funcionan desde las 8:52 del domingo. Y si la tarjeta hubiera caído un martes a media mañana, con Jorge en plena instalación, ¿quién le avisa que la ONT nueva no se va a poder activar? La respuesta no la tiene el FSM solo: la tiene la conversación entre el FSM y los sistemas que lo rodean. Este capítulo recorre esa conversación, sistema por sistema.

## La analogía de la central de taxis

> **Imagínalo así.** Piensa en una central de taxis de las de antes. Los pedidos le llegan por muchas ventanillas: el hotel llama, la clínica manda un mensaje, el aeropuerto tiene un mostrador propio. La central no es dueña de los huéspedes del hotel ni de los pacientes de la clínica: recibe un pedido con un nombre, una dirección y una hora, y decide qué auto va. Cuando el auto sale, avisa a la ventanilla que lo pidió, y es la ventanilla la que le dice a su cliente «su taxi llega en ocho minutos». Al final del día, la central le pasa a la administración los kilómetros, el combustible y lo que hay que pagarle a cada chofer. Si un día se corta una avenida, la central no espera a que cada pasajero se queje: avisa a todas las ventanillas que los viajes por esa zona se atrasan.

El FSM (*Field Service Management*, gestión del servicio en campo) es esa central. Las ventanillas son cuatro sistemas vecinos, cada uno con su propio curso:

- El **CRM** (*Customer Relationship Management*, gestión de la relación con el cliente), dueño del cliente, de sus casos y de los avisos que recibe.
- El **OSS** (*Operations Support Systems*, sistemas de soporte a la operación), dueño de la orden de servicio, del inventario de red y de la activación.
- El **NMS** (*Network Management System*, sistema de gestión de red), dueño de las alarmas, junto con el sistema de tickets que ordena la atención de las fallas.
- El **ERP** (*Enterprise Resource Planning*, planificación de recursos de la empresa), dueño de la contabilidad, las compras y el costo de los materiales.

El curso [Arquitectura de los sistemas de un telco, cap. 7](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html) dibuja la ficha del FSM dentro del mapa completo del operador. Aquí se mira el mismo mapa desde adentro de la central: qué entra, qué sale y qué hace el FSM con cada mensaje.

*Diagrama: **El FSM y sus cuatro ventanillas.** En el centro, el FSM con lo que es suyo: la orden de trabajo y la cita, la asignación y la ruta, las evidencias del cierre y el stock de cada camioneta. En las esquinas, los cuatro vecinos, cada uno con lo que **entra** al FSM desde él y lo que **sale** del FSM hacia él: el CRM manda el caso del cliente (a través del sistema de tickets) y recibe el estado de la visita y la hora estimada de llegada; el NMS y los tickets mandan el ticket de red y la avería masiva y reciben la suspensión y el cierre con su causa; el OSS manda la tarea de campo y recibe la serie, la potencia y el puerto usado; el ERP no pide visitas, solo recibe consumos, equipos recuperados y la liquidación. Las flechas continuas son pedidos que esperan respuesta; las discontinuas, avisos que el FSM publica en el bus de eventos. Abajo, la app del técnico, la única que habla con el FSM sin pasar por nadie.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-1))

Hay una regla que ordena todo el capítulo, y conviene decirla al principio: **el FSM no guarda copias de lo que no es suyo**. El nombre de Carmen, su plan o el puerto de la OLT donde está su ONT no son datos del FSM. Llegan con la orden, como una foto del momento, o se consultan cuando hacen falta. Lo que el FSM sí guarda, y nadie más, es la visita: quién fue, cuándo llegó, qué encontró, qué instaló y cómo quedó.

## Desde el CRM: el caso que se vuelve visita

Tres meses después de su instalación, la ONT de Carmen, en la casa 214, se pone en rojo. Ella escribe por WhatsApp y Lucía, en Contacto Uno, abre un **caso** (*case*) en el CRM: el registro de lo que la clienta pidió o reclamó, con su historia. Lucía hace las preguntas del guion, ve que no hay ninguna falla conocida en su zona y que la ONT no tiene luz. Eso no se arregla por teléfono.

En Fibra Ejemplo, el caso no crea la orden de trabajo directamente: pasa por el **sistema de tickets** (*trouble ticketing*), que es el dueño del problema técnico, con su SLA y su código de causa. El ticket pide la visita al FSM. En operadores más chicos, el CRM crea la orden directo; la idea es la misma, con un salto menos. Lo que importa es qué viaja en el pedido:

- **Quién y dónde**: el número de cliente (48214), el servicio afectado (`SRV-48214-01`) y la dirección con sus coordenadas (`DIR-ACA-14-214`).
- **Qué pasa**: el tipo de orden (reparación), el síntoma («ONT con luz roja») y lo que ya se probó.
- **Cuándo**: la ventana que eligió Carmen y la prioridad, que sale del SLA del ticket.
- **De dónde viene**: el número del ticket y el del caso, para que el aviso de vuelta encuentre su camino.

El FSM agenda, asigna a Raúl, el técnico de reparaciones, y, desde ese momento, **cada cambio de estado de la orden vuelve hacia atrás**: agendada, asignada, en camino, en sitio, completada. El sistema de tickets lo usa para su reloj del SLA; el CRM, para que Lucía o cualquier otro agente vea en la ficha de Carmen «técnico en sitio desde las 10:57» sin llamar a nadie. Cuando Raúl cierra con el código de causa «latiguillo dañado» y una foto del latiguillo nuevo, el ticket se resuelve, y el CRM escribe en la historia de la clienta qué pasó y cuándo. El caso, el aviso y la encuesta posterior son trabajo del CRM; el curso [CRM](https://aaramirez.github.io/sistemas-crm/temario.html) los cuenta a fondo.

*Diagrama: **La reparación de Carmen, de la conversación a la visita y de vuelta.** Cinco participantes: Carmen, el CRM con Lucía, el sistema de tickets, el FSM y la app de Raúl; el tiempo corre hacia abajo. En «abrir» (① a ③), Carmen escribe, Lucía abre el caso y el caso abre un ticket. En «pedir» (④ y ⑤), el ticket pide la visita con el cliente, el servicio, el síntoma y la prioridad, y el FSM contesta con el número de orden y la ventana. En «visitar» (⑥ a ⑧), la orden llega a la app de Jorge, que avisa en camino y en sitio. En «cerrar» (⑨ a ⑪), Jorge cierra con causa y foto, el FSM avisa al ticket y el ticket resuelve y escribe en el CRM. Las flechas continuas son pedidos que esperan respuesta; las discontinuas, avisos que viajan por el bus.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-2))

Fíjate en las flechas discontinuas del diagrama: casi todo lo que vuelve es un **evento** (*event*), un aviso de algo que ya pasó, que el FSM publica una vez y que lee quien lo necesite. El FSM no llama al CRM para contarle que Raúl llegó: publica «la orden pasó a en sitio» y sigue con lo suyo. Si mañana otro sistema quiere saberlo, se suscribe, y el FSM no cambia nada.

## Desde el OSS: la tarea de campo dentro de la orden de servicio

La instalación de Carmen empezó en otro lado. Cuando ella contrató, el pedido comercial `PC-48213` se volvió en el OSS la orden de servicio `OS-77120`, y el gestor de órdenes, al descomponerla, encontró que la casa 214 no tenía acometida. Esa regla del catálogo produjo una **tarea de campo**: una orden de trabajo hija de la orden de servicio. El curso [OSS, cap. 9 «Fuerza de campo»](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) cuenta esa decisión y las dos APIs públicas del TM Forum que usa este tramo: la **TMF646** para buscar y reservar la cita y la **TMF697** para crear la orden de trabajo.

Lo que llega al FSM es distinto de lo que llega desde un caso. Además del cliente, la dirección y la ventana, el OSS manda los **datos técnicos reservados**: la caja `NAP-ACA-14` y su puerto 6, el puerto `0/5/3` de la `OLT-NORTE-1` y el modelo de ONT que corresponde al plan. El FSM no los decide ni los cambia: los muestra en la app de Jorge, que los necesita para saber a qué caja subir.

Y lo que vuelve también es distinto. La orden de servicio está **detenida esperando a la visita**: el gestor de órdenes no puede activar el servicio hasta que la orden de trabajo vuelva completada, porque necesita lo que Jorge registró en la casa. Por eso el cierre de una instalación no es un aviso más: es el mensaje que destraba la orden de servicio. Trae tres datos que el OSS no tiene de otra manera:

1. **La serie de la ONT instalada**, escaneada y no escrita a mano: `EJMP0002D214`. Con ella, el orquestador autoriza la ONT en la OLT.
2. **La potencia medida en la roseta**: −21,4 dBm, dentro del rango de la ONT (−8 a −27 dBm) y mejor que el umbral de aceptación de Fibra Ejemplo, −24 dBm.
3. **Lo que se usó de la planta**: el puerto de la caja, que pasa de reservado a ocupado.

El cuidado está en el primer dato. En la casa 231, otra cuadrilla cerró con la serie `EJMP0002E351` cuando la ONT colgada en la pared era la `EJMP0002E531`: dos dígitos invertidos. El OSS intentó autorizar una ONT que no estaba ahí, la orden cayó a la bandeja de excepciones y el inventario quedó con dos mentiras. Ese caso, que OSS cuenta desde su lado, es un problema de integración antes que de digitación: el FSM aceptó un dato que podía validar. El capítulo [«Medir y activar desde campo»](https://aaramirez.github.io/gestion-de-servicio-en-campo/08-medir-y-activar.html) muestra cómo la app compara la serie con lo que ve la OLT antes de dejar cerrar.

Una orden de servicio puede producir más de una orden de trabajo. Un traslado son dos visitas, una en la casa nueva y otra para retirar el equipo de la vieja; una baja es un retiro (como el de Carmen, `OS-91802`, cuando se da de baja). En todos los casos la relación es la misma: el OSS es el dueño del *qué* y del *para qué*; el FSM, del *quién*, el *cuándo* y el *cómo quedó*.

## Desde el NMS: la falla que pide visita y la avería masiva

El tercer origen de órdenes es la red misma. Cuando el NMS detecta algo que no se arregla a distancia, como una caja de manzana con humedad, un cable cortado o una tarjeta muerta, el sistema de tickets abre un ticket de red y le pide al FSM una orden: esta vez sin cliente que llamó, con una dirección que es un poste, una caja o una central, y con una habilidad distinta, porque empalmar un cable troncal no es instalar una ONT. El curso [NMS](https://aaramirez.github.io/nms/temario.html) explica cómo se detecta y se correlaciona la falla; aquí importa lo que llega al FSM.

Pero la integración más valiosa con el NMS no es la que crea órdenes: es la que **cambia las que ya existen**. Volvamos al domingo. A las 3:12, la `OLT-NORTE-1` avisa que la tarjeta 5 no responde. El NMS correlaciona cientos de avisos de ONT en una sola alarma, la gestión de servicio calcula el impacto (unos 410 servicios de Las Acacias) y el sistema de tickets abre el ticket padre, el problema `PS-3108`. Ese ticket le avisa al FSM con un evento: **avería masiva abierta, zona Las Acacias, tarjeta 5 de la `OLT-NORTE-1`**.

Con ese aviso, el FSM hace tres cosas:

- **Crea una orden urgente** para cambiar la tarjeta en la central Norte, con la habilidad de planta interna, y la asigna a la guardia.
- **Agrupa lo que llega después**. Cuando entra una reparación de una casa que cuelga de la tarjeta 5, el FSM no la agenda: la vincula al ticket padre, y el CRM le dice al cliente que hay una avería en su zona y cuándo se espera resolverla. Los treinta reclamos de la madrugada quedan colgando del problema, no de treinta visitas.
- **Suspende lo que está en curso**. Un domingo de madrugada no hay nada en la calle, pero si la tarjeta hubiera caído un martes a las diez, las órdenes del barrio que dependen de la red pasarían a suspendidas con el motivo «avería masiva `PS-3108`»: no tiene sentido mandar a Raúl a revisar una ONT sin luz cuando toda la tarjeta está caída, ni que Jorge instale una ONT que no se podría activar. Cada suspensión sale como evento, y el CRM avisa a esos clientes que su visita se mueve.

A las 8:52 la tarjeta nueva levanta, el NMS despeja la alarma y el ticket padre se resuelve. Otro evento vuelve al FSM: **avería masiva resuelta**. Ahora las reparaciones vinculadas se revisan una por una: el FSM le pregunta al gestor de OLT si la ONT de cada casa volvió a estar en línea. Si volvió, la orden se cancela con el código `CANCELADA_AVERIA_MASIVA`, que no cuenta como visita ni como reincidencia (el capítulo [«Reincidencias»](https://aaramirez.github.io/gestion-de-servicio-en-campo/13-reincidencias.html) explica por qué esa exclusión importa), y el CRM le confirma al cliente. Si sigue sin luz, la falla era otra y la orden se agenda como cualquier reparación. Las suspendidas, si las hubo, se reagendan con prioridad.

Los datos del curso cuentan cómo fue ese domingo en Fibra Ejemplo, que todavía no tenía esta integración: las treinta reparaciones se agendaron para el lunes, ocho se cancelaron a tiempo y veintidós se visitaron, para encontrar casas que ya navegaban. Veintidós visitas son casi un día entero de tres técnicos.

*Diagrama: **La avería masiva del domingo, mensaje por mensaje.** Seis participantes: la `OLT-NORTE-1`, el NMS, el sistema de tickets, el FSM, el CRM y la app de la guardia. En «detectar» (① y ②), la OLT avisa y el NMS correlaciona en una alarma. En «abrir» (③ y ④), el ticket padre `PS-3108` avisa al FSM y el FSM manda a la guardia a la central. En «agrupar» (⑤ a ⑦), desde las 3:31 cada reparación nueva del barrio se vincula al padre en lugar de agendarse, y el CRM avisa a cada cliente. En «volver» (⑧ a ⑩), la tarjeta levanta a las 8:52, el ticket se resuelve y el FSM cancela las reparaciones de las casas cuya ONT volvió. A la derecha, cuándo pasa cada fase: de las 3:12 a las 8:52, 340 minutos.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-3))

Pruébalo. El laboratorio reproduce la mañana del domingo con la integración prendida y apagada.

> **Laboratorio interactivo: Sigue la orden entre sistemas**
>
> Avanza paso a paso por el domingo y el lunes, y mira qué mensaje viaja a cada sistema y qué ve el cliente en cada momento. Después apaga la integración entre el NMS y el FSM y repite: cuenta cuántas visitas salen a casas que no tenían nada que arreglar.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-lab-1

La avería masiva también le enseña algo al despachador. Ismael, el despachador de la central Norte, llega el lunes a las 7:30 y encuentra el tablero limpio: las dieciséis órdenes del lunes, la orden urgente del domingo cerrada y ninguna reparación de la avería. Sin la integración, encuentra treinta reparaciones nuevas para el lunes y tiene que descubrir, una por una, cuáles eran de la tarjeta 5.

## Hacia el ERP: materiales, equipos recuperados y liquidación

El cuarto vecino no manda órdenes: **recibe las consecuencias económicas de cada visita**. El FSM sabe qué se usó en cada orden; el ERP sabe cuánto cuesta y en qué cuenta contable va. Son tres corrientes de datos:

- **Consumos de materiales.** Cuando Jorge cierra la instalación de Carmen, el FSM registra la ONT `EJMP0002D214` que salió de su camioneta, unos 40 metros de cable de acometida, dos conectores y una roseta. El FSM descuenta su propio stock de la camioneta (el capítulo [«El inventario en campo»](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html) lo trata a fondo) y le pasa al ERP el movimiento: qué salió, de qué bodega móvil y para qué orden. El ERP lo valoriza al costo y lo imputa: una instalación nueva es inversión; una reparación, gasto de mantenimiento.
- **Equipos recuperados.** El retiro de una ONT vieja o la tarjeta dañada del domingo vuelven a la bodega con su serie y su estado («funciona», «a revisar», «dañada»). El FSM avisa al ERP, que la reincorpora al stock o abre el reclamo al fabricante; el capítulo [«Garantías y RMA»](https://aaramirez.github.io/gestion-de-servicio-en-campo/12-garantias-y-rma.html) sigue ese viaje.
- **Liquidación de contratistas.** Cuadrillas del Valle cobra por baremo: un precio por tipo de orden completada, con bonos y descuentos por calidad y reincidencia. El FSM tiene las órdenes con sus códigos de cierre; el ERP paga. A fin de mes, el FSM entrega la lista de órdenes liquidables por contratista y el ERP genera la factura a pagar.

Fíjate en que las tres corrientes tienen ritmos distintos. Un consumo conviene mandarlo enseguida, como evento, porque el stock de la camioneta y el de la bodega tienen que coincidir durante el día. La liquidación, en cambio, se cierra una vez por mes, y suele viajar en un **proceso por lotes** (*batch*): un archivo o una consulta que se procesa de una vez, después de que calidad revisó las órdenes del mes. El capítulo [«De la reincidencia a la causa raíz»](https://aaramirez.github.io/gestion-de-servicio-en-campo/14-causa-raiz-y-contratistas.html) muestra cómo se arma ese pago. El asiento contable, las compras de reposición y el costeo son del curso [ERP](https://aaramirez.github.io/sistemas-erp/temario.html).

## «El técnico va en camino»: el FSM calcula, el CRM avisa

Es la integración que más ve el cliente y la que más llamadas ahorra. La clienta de la casa 330 tiene una instalación con ventana de 14:00 a 17:00. A las 15:40 todavía no llegó nadie y no sabe si salir a buscar a sus hijos al colegio. Si llama a Contacto Uno a preguntar «¿dónde está el técnico?», esa llamada le cuesta al operador unos minutos de agente y no arregla nada.

La solución es un aviso proactivo, y su diseño reparte bien el trabajo:

1. **El FSM calcula la hora estimada de llegada**, la **ETA** (*Estimated Time of Arrival*). Sabe dónde está el técnico (el **GPS**, *Global Positioning System*, sistema de posicionamiento global, de su teléfono), qué orden tiene antes, cuánto le falta para terminarla y cuánto tarda el viaje según la matriz de tiempos de la ruta (el capítulo [«Rutas»](https://aaramirez.github.io/gestion-de-servicio-en-campo/06-rutas.html) cuenta cómo se calcula). Nadie más tiene esos datos.
2. **El FSM publica un evento** cuando la ETA cambia de manera que importa: cuando el técnico sale hacia la casa, cuando la llegada se mueve más de cierto margen o cuando ya no va a llegar dentro de la ventana.
3. **El CRM decide cómo y si avisar**: por qué canal (SMS, WhatsApp, la app), con qué plantilla, si el cliente aceptó recibir mensajes y si ya le mandó otro hace cinco minutos. El CRM es el dueño del canal y del consentimiento, y es el que guarda en la historia del cliente qué se le dijo.

Así, cuando Jorge cierra la visita anterior a las 15:45 y sale hacia la casa 330, el FSM publica «en camino, ETA 16:05» y la clienta recibe un WhatsApp con el nombre de Jorge, su foto y un enlace para ver la camioneta acercarse. Si Jorge se encuentra un corte de calle y la ETA pasa a 16:25, el FSM vuelve a publicar y el CRM manda una corrección. Si la ETA cae fuera de la ventana, el aviso cambia de tono: «su técnico llegará después de las 17:00; responda 1 para mantener la visita o 2 para reagendar». Esa respuesta vuelve al CRM y del CRM al FSM, como un pedido de reprogramación.

*Diagrama: **El aviso «va en camino».** Cinco participantes: la app de Jorge, el FSM, el bus de eventos, el CRM y el teléfono de la clienta de la casa 330. En «salir» (① y ②), la app marca en camino con la posición y el FSM calcula la ETA con la ruta. En «avisar» (③ a ⑤), el FSM publica el evento con la ETA, el CRM lo lee, elige el canal y envía el mensaje. En «corregir» (⑥ a ⑧), un atraso de veinte minutos mueve la ETA, el FSM vuelve a publicar porque superó el margen y la clienta recibe la corrección. En «llegar» (⑨), la app marca en sitio y el CRM deja de avisar. El FSM no conoce el canal ni la plantilla; el CRM no calcula la ruta.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-4))

La regla de cuándo avisar es una decisión de negocio con números detrás. Avisar demasiado pronto, cuando el técnico todavía tiene dos visitas por delante, da una hora que casi seguro va a cambiar. Avisar solo al salir deja al cliente sin información las primeras horas de la ventana. Volver a avisar por cada minuto de diferencia satura al cliente. Mueve la regla y mira cuántas llamadas de «¿dónde está el técnico?» llegan al call center.

> **Laboratorio interactivo: El aviso a tiempo**
>
> Mueve el atraso típico de los técnicos, el margen para volver a avisar y la regla de aviso, y mira en la línea de tiempo cuándo recibe cada cliente su mensaje. Abajo, cuántos clientes llaman a preguntar y cuántos mensajes se mandan en un día de veintiocho visitas.
>
> Modelo simplificado de un día con 28 visitas en tres ventanas de tres horas. Los porcentajes de clientes que llaman son de ejemplo.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-lab-2

## Identificadores comunes, eventos y qué pasa cuando un sistema no responde

Todo lo anterior funciona por un detalle que no se ve: **cada sistema sabe de qué está hablando el otro**. Cuando el FSM publica «la orden pasó a en sitio», el CRM tiene que saber a qué cliente y a qué caso pertenece; cuando cierra una instalación, el OSS tiene que encontrar su orden de servicio. Eso se logra con **identificadores comunes**: cada dato lo numera su dueño, y los demás guardan ese número tal cual, sin inventar el suyo.

| Identificador | Ejemplo | Lo numera | Para qué lo usa el FSM |
|---|---|---|---|
| Cliente | `48214` | CRM | Para que el estado vuelva a la ficha de Carmen |
| Servicio | `SRV-48214-01` | OSS (inventario) | Para saber qué servicio afecta la visita y si cuelga de una avería |
| Dirección | `DIR-ACA-14-214` | OSS (GIS) | Para ubicar la casa y su caja en el mapa |
| Orden de servicio | `OS-77120` | OSS (gestor de órdenes) | Para que el cierre destrabe la orden correcta |
| Ticket o problema | `PS-3108` | Sistema de tickets | Para agrupar y suspender, y para avisar al cerrar |
| Orden de trabajo | `OT-30165` | FSM | El número propio de la visita, que los demás guardan |
| Serie del equipo | `EJMP0002D214` | Fabricante (y el inventario) | Para que el OSS active la ONT que de verdad se instaló |

En los datos del curso, la reparación de la luz roja de Carmen es la orden de trabajo `OT-30165`, del 21 de octubre. El número es del FSM; adentro, la orden guarda tal cual el del cliente, el del servicio y el del ticket, y no los renumera nunca.

Los avisos entre sistemas viajan por un **bus de eventos** (*event bus*), el sistema que recibe cada aviso y lo reparte a los que se suscribieron. En el mapa de Fibra Ejemplo, el gestor de órdenes publica `visita.solicitada` y el FSM contesta, al cerrar, con `visita.terminada`. En el código de ejemplo de este curso, cada aviso lleva un destino y un tipo: `cita_confirmada`, `tecnico_en_camino` y `orden_completada` para el CRM, `resultado_de_campo` para el OSS (el `visita.terminada` del mapa) y `consumo_de_materiales` para el ERP. El curso [Arquitectura de los sistemas de un telco, cap. 9](https://aaramirez.github.io/arquitectura-de-sistemas-telco/09-apis-eventos-y-buses.html) explica cuándo conviene una **API** (*Application Programming Interface*, interfaz de programación de aplicaciones), que pregunta y espera, y cuándo un evento, que avisa y sigue. Para el FSM la regla es sencilla: **se pregunta por API lo que el técnico necesita ya**, como los datos del cliente al abrir la orden o el resultado de activar la ONT, y **se avisa por evento lo que a otros les importa**, como cada cambio de estado.

Mira el contrato público de la orden de trabajo y busca en él estas mismas ideas.

### Práctica (en la terminal): Lee el contrato de una orden de trabajo (TMF697)

Vas a descargar la especificación pública de la API TMF697 *Work Order*, versión 4.0.0, del repositorio del TM Forum en GitHub, y listar sus estados, sus avisos y los campos que apuntan a otros sistemas. Necesitas Python 3 y nada más. Guarda este programa como `leer_tmf697.py`:

```
import json
import urllib.request

URL = ("https://raw.githubusercontent.com/tmforum-apis/TMF697_Work_Order/"
       "main/TMF697-WorkOrder-v4.0.0.swagger.json")

with urllib.request.urlopen(URL) as r:
    api = json.load(r)

defs = api["definitions"]
print("Estados de la orden de trabajo:")
print("  " + ", ".join(defs["WorkOrderStateType"]["enum"]))
print("Avisos que publica (rutas /listener/):")
for ruta in api["paths"]:
    if ruta.startswith("/listener/"):
        print("  " + ruta.replace("/listener/", ""))
print("Campos que apuntan a otros sistemas:")
for campo in ["externalId", "order", "relatedEntity", "relatedParty",
              "appointment", "place", "workOrderRelationship"]:
    p = defs["WorkOrder"]["properties"][campo]
    ref = p.get("$ref") or p.get("items", {}).get("$ref") or p.get("type")
    lista = " (lista)" if p.get("type") == "array" else ""
    print(f"  {campo:22} -> {ref.split('/')[-1]}{lista}")
```

```
# Windows
python leer_tmf697.py

# macOS y Linux
python3 leer_tmf697.py
```

1. Compara la lista de estados con los del capítulo [«El ciclo de vida de la orden»](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html): ¿cuál corresponde a «suspendida»?
2. Busca entre los avisos el que publicaría el FSM en cada cambio de estado.
3. Mira los campos del final y decide cuál guardaría el número `OS-77120` y cuál el ticket `PS-3108`.

**Qué observar:** la norma tiene once estados y uno de ellos es `held` (retenida), el que usa el FSM para la suspensión por avería masiva; `failed` y `cancelled` son estados distintos, como en el capítulo 3. El aviso `workOrderStateChangeEvent` es el «cambió de estado» que leen el CRM y el sistema de tickets. Y casi todo lo que apunta afuera es una **referencia** (`OrderRef`, `RelatedEntity`, `AppointmentRef`), no una copia: la orden de trabajo guarda el número de la orden de servicio, del ticket y de la cita, no sus datos. `externalId` es el número que le dio quien la pidió. Es la regla del capítulo escrita en un contrato.

Queda la pregunta incómoda: **¿qué pasa cuando un sistema no responde?** Pasa todos los días, y cada caso tiene su respuesta:

- **El CRM está caído.** Los eventos del FSM esperan en el bus. Cuando el CRM vuelve, lee lo pendiente en orden y la ficha de Carmen se pone al día. Ningún técnico se entera.
- **El FSM está caído.** El pedido de visita del OSS queda en el bus como un mensaje que nadie leyó, y se procesa al volver; el curso de Arquitectura lo muestra en la práctica del capítulo 13. Lo que no puede esperar es la app del técnico: por eso trabaja sin conexión, con todo lo del día guardado en el teléfono (el capítulo [«La app sin conexión»](https://aaramirez.github.io/gestion-de-servicio-en-campo/18-app-sin-conexion-y-pruebas.html) lo programa).
- **El ERP está caído.** Los consumos se acumulan y se mandan al volver. Durante ese rato, el stock contable va atrasado respecto del de la camioneta, y no pasa nada grave mientras nadie cierre el mes.
- **El gestor de OLT no contesta cuando Jorge activa la ONT.** Aquí sí hay alguien esperando. La app muestra el error, el FSM reintenta y, si no se resuelve en unos minutos, la orden queda completada en lo físico y la activación pasa a la bandeja de excepciones del OSS, con un dueño que no es Jorge.

Dos mecanismos hacen que nada se pierda ni se duplique en esos reintentos. El primero es la **bandeja de salida** (*outbox*, en inglés *transactional outbox*): el FSM guarda el cambio de estado y el aviso por enviar en la misma transacción de su base de datos, y un proceso aparte los publica, de modo que un aviso puede salir dos veces pero nunca cero. El segundo es la **idempotencia** (*idempotency*): cada aviso y cada pedido llevan un identificador fijo, y quien los recibe reconoce el repetido. Si el gestor de órdenes manda dos veces el mismo pedido de visita porque no recibió la respuesta, el FSM crea una sola orden. El curso de Arquitectura explica el porqué en su [capítulo 10](https://aaramirez.github.io/arquitectura-de-sistemas-telco/10-orquestacion-y-sagas.html); el capítulo siguiente, [«Construir el núcleo»](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html), los programa dentro del FSM.

*Diagrama: **Los identificadores que unen la visita con el resto.** En el centro, la orden de trabajo `OT-30165`, la luz roja de Carmen. A su alrededor, cada identificador con el color de su sistema dueño: el cliente `48214` y el caso (CRM), el ticket (sistema de tickets), el servicio `SRV-48214-01` y la dirección `DIR-ACA-14-214` (OSS) y la serie `EJMP0002D214` (fabricante e inventario). Abajo, un recuadro por cada sistema que no responde y lo que pasa con sus mensajes: los del CRM y el ERP esperan en el bus; si el FSM está caído, la app del técnico sigue sin conexión; y la activación que no responde va a la bandeja de excepciones.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/16-integraciones.html#16-diagrama-5))

> **Un caso real.** Un operador FTTH de la región tenía un FSM moderno y un CRM moderno, pero conectados por un proceso que cada noche copiaba las órdenes del día. Durante el día, los agentes no veían el estado de las visitas y, cuando un cliente preguntaba por su técnico, llamaban al despacho, que llamaba al técnico. Las llamadas de «¿dónde está el técnico?» eran una de las primeras causas de contacto. El arreglo tuvo dos partes: el FSM empezó a publicar cada cambio de estado como evento, y el aviso «va en camino» se armó en el CRM a partir de esos eventos, con una regla de corrección cuando la llegada se movía más de veinte minutos. Las llamadas por ese motivo bajaron a una fracción, y el despacho recuperó horas que gastaba de telefonista. La lección: el dato ya existía; lo que faltaba era que viajara a tiempo al sistema que habla con el cliente.

> **En la práctica.** Si atiendes clientes y uno pregunta por su técnico, la respuesta debería estar en la ficha, no en una llamada al despacho: si no lo está, el problema es de integración y vale la pena reportarlo. Si despachas, antes de mandar a alguien a una reparación mira si el servicio cuelga de una avería abierta. Si trabajas en finanzas y los consumos del FSM no cuadran con el stock contable, pregunta primero si alguna integración estuvo caída y cuándo se puso al día. Y si diseñas una integración nueva, haz las tres preguntas del capítulo: quién es el dueño del dato, si quien lo pide necesita la respuesta ya, y qué pasa con el mensaje si el otro lado no contesta.

Lo que te llevas: **el FSM no guarda copias de lo que no es suyo: recibe la orden con un identificador común, publica cada cambio de estado y deja que cada sistema actúe.** El CRM habla con el cliente, el OSS activa la red, el NMS y los tickets avisan de las averías y el ERP pone el precio; el FSM es el dueño de la visita y de lo que se aprendió en ella.

### Pruébate

- **¿Por qué el FSM no le manda el mensaje «va en camino» directamente al cliente?**
  Respuesta: Porque el canal, la plantilla y el consentimiento del cliente son del CRM, que además guarda en la historia qué se le dijo. El FSM calcula la ETA, que solo él puede calcular, y publica el evento; el CRM decide cómo y si avisar.
- **¿Qué tres datos del cierre de una instalación necesita el OSS para seguir con la orden de servicio?**
  Respuesta: La serie de la ONT instalada, la potencia medida en la roseta y el puerto de la caja que quedó ocupado.
- **Durante la caída de la tarjeta 5, entra una reparación nueva de una casa del puerto `0/5/3`. ¿Qué hace el FSM?**
  Respuesta: No la agenda: la vincula al ticket padre `PS-3108` y la deja suspendida hasta que la avería se resuelva, porque mandar una visita no arreglaría nada.
- **¿Por qué una reparación cancelada como «resuelta por avería masiva» no debe contar como reincidencia?**
  Respuesta: Porque la falla no fue de la casa ni del técnico, sino de la red; contarla ensuciaría el indicador y castigaría a quien no tuvo nada que ver.
- **El CRM estuvo caído una hora. ¿Se perdieron los cambios de estado de las órdenes de esa hora?**
  Respuesta: No. Los eventos esperaron en el bus y el CRM los leyó al volver, en orden.
- **¿Por qué la liquidación de un contratista puede viajar en un lote mensual y el consumo de materiales no?**
  Respuesta: Porque la liquidación se cierra una vez por mes, después de la revisión de calidad, mientras que el stock de la camioneta y el de la bodega tienen que coincidir durante el día.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un *webhook* y en qué se diferencia de suscribirse a un tema en un bus de eventos?
   Pista: busca «webhook vs message broker».
2. ¿Cómo se calcula la posición de un teléfono cuando no hay señal de GPS, por ejemplo dentro de un edificio?
   Pista: busca «A-GPS» y «posicionamiento por Wi-Fi».
3. ¿Qué reglas pone WhatsApp Business a los mensajes que una empresa envía sin que el cliente haya escrito antes?
   Pista: busca «WhatsApp Business plantillas de mensaje fuera de la ventana de 24 horas».
4. ¿Qué es la consistencia eventual y qué problemas trae mostrarle al cliente un estado que todavía no llegó a todos los sistemas?
   Pista: busca «eventual consistency».
5. ¿Qué diferencia hay entre una orden de trabajo y una cita en los modelos del TM Forum, y por qué son dos APIs distintas?
   Pista: compara TMF646 y TMF697.

### Para saber más

- [Fuerza de campo, capítulo 9 del curso OSS](https://aaramirez.github.io/oss/09-fuerza-de-campo.html) · lectura
- [Vigilar, atender y reparar, capítulo 7 de Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/07-vigilar-atender-y-reparar.html) · lectura
- [APIs, eventos y buses, capítulo 9 de Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/09-apis-eventos-y-buses.html) · lectura
- [Especificación TMF697 Work Order en GitHub (inglés)](https://github.com/tmforum-apis/TMF697_Work_Order) · norma
- [Especificación TMF646 Appointment en GitHub (inglés)](https://github.com/tmforum-apis/TMF646_AppointmentManagement) · norma

---

# Construir un FSM: modelo de datos, máquina de estados, API y eventos

*Debajo de la consola del despachador y de la app del técnico hay cuatro piezas que deciden si el FSM es confiable: unas tablas bien pensadas, una máquina de estados que no deja cerrar lo que nadie empezó, una API que la expone y unos eventos que nunca se pierden ni se duplican. Este capítulo las construye con Python, FastAPI y SQLite, y compara el resultado con un FSM de código abierto.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html.

Ramiro, el desarrollador líder del servicio de órdenes de Fibra Ejemplo, recibe un pedido de Leonor, la supervisora de campo: «Ayer se cerró una orden que nunca pasó por "en sitio". El técnico dice que estaba en la casa, el sistema dice que no llegó nunca, y el contratista la quiere cobrar». Ramiro abre la base de datos y encuentra lo que temía: la orden tiene un solo campo de estado, que dice `completada`, y nada más. No hay forma de saber por qué estados pasó, quién la movió ni cuándo.

Ese pedido es el punto de partida de este capítulo. Lo que Leonor necesita no es un informe nuevo: es un núcleo de FSM construido de otra manera, donde las reglas de la orden vivan en un solo lugar, cada cambio quede guardado y cada aviso a otro sistema salga una vez y solo una vez. El capítulo arma ese núcleo pieza por pieza. Las secciones con código están marcadas: si no programas, lee el texto y los diagramas, y salta los bloques de código sin perder el hilo.

## Las entidades: de qué está hecha una orden

> **Imagínalo así.** Piensa en la ficha de un paciente en una clínica. Hay una carpeta por paciente, pero adentro no hay una sola hoja: hay una por cada consulta, con el médico que la atendió, lo que encontró, los remedios que recetó y las radiografías. Y en la primera página, una lista con cada vez que el paciente fue internado, dado de alta o derivado, con fecha y firma. Nadie borra una hoja vieja para escribir encima: se agrega una nueva.

El **modelo de datos** (*data model*) es la decisión de qué cosas guarda el sistema y cómo se relacionan. Para un FSM, las cosas que importan son nueve, y todas ya aparecieron en el curso:

- La **orden de trabajo**: qué hay que hacer, dónde, para quién, en qué ventana, con qué prioridad y qué habilidad pide (capítulo [«Tipos de orden»](https://aaramirez.github.io/gestion-de-servicio-en-campo/02-tipos-de-orden.html)).
- La **visita**: cada vez que un técnico va a la casa. Una orden puede tener varias, porque el cliente no estaba o faltó material (capítulo [«El ciclo de vida de la orden»](https://aaramirez.github.io/gestion-de-servicio-en-campo/03-ciclo-de-vida-de-la-orden.html)).
- El **técnico**, con su empresa (propia o Cuadrillas del Valle), su zona y su turno; y sus **habilidades**, en una tabla aparte, porque un técnico tiene varias y cada habilidad la tienen varios técnicos.
- La **zona**, que agrupa casas y técnicos (en los datos del curso, `ACA-1` y `ACA-2`).
- La **ventana** de la cita, que suele guardarse como dos campos de la orden: inicio y fin.
- El **material** usado y el **serial** de cada equipo instalado o retirado (capítulo [«El inventario en campo»](https://aaramirez.github.io/gestion-de-servicio-en-campo/09-inventario-en-campo.html)).
- La **evidencia**: fotos, firma y mediciones, con su huella para probar que no se cambiaron (capítulo [«La app del técnico»](https://aaramirez.github.io/gestion-de-servicio-en-campo/07-app-del-tecnico.html)).

A esas nueve se suman dos tablas que no se ven en ninguna pantalla y son las que más importan en este capítulo: la **historia de eventos** de cada orden y la **bandeja de salida** de mensajes. Se explican más abajo. La API de la práctica construye justo esas tres: `ordenes`, `eventos` y `bandeja`; las demás están en los archivos de datos del curso (`tecnicos.csv`, `consumos.csv`, `mediciones.csv`) y agregarlas como tablas es el paso siguiente.

*Diagrama: **El modelo de datos del FSM.** En el centro, la orden, con sus datos y su estado actual. Abajo, la visita: una orden tiene muchas. A la derecha, el técnico, que hace las visitas y tiene varias habilidades (una relación de muchos a muchos) y una zona. A la izquierda, lo que deja cada visita: materiales usados, seriales instalados o retirados y evidencias. Arriba, las dos tablas ocultas: la historia de eventos de la orden y su bandeja de salida. El extremo con tres patas de cada línea marca el lado «muchos» de la relación. El diseño de tablas en general está en el curso «Bases de datos».* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-1))

La forma de escribir estas tablas es **SQL** (*Structured Query Language*, lenguaje de consultas estructurado), el idioma de casi todas las bases de datos; el curso [Bases de datos](https://aaramirez.github.io/bases-de-datos/temario.html) lo enseña desde cero. En las prácticas se usa **SQLite**, una base de datos que vive en un solo archivo y viene incluida en Python: no hay servidor que instalar.

Mira cómo se ve una orden real de Las Acacias con todas sus tablas alrededor.

> **Laboratorio interactivo: Esquema vivo**
>
> Elige una orden de Las Acacias y mira qué filas de cada tabla le pertenecen: sus visitas, el técnico y sus habilidades, los materiales, los seriales, las evidencias y su historia de eventos. Prueba con la instalación que necesitó dos visitas y con la de la casa 323, que tiene dos datos fuera de regla.
>
> Toca una tabla del esquema (o usa Tab y Enter) para ver sus filas.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-lab-1

## La máquina de estados en código: transiciones, guardas y efectos

El capítulo 3 dibujó los estados de la orden y quién mueve cada uno. Para el programa, esos dibujos se vuelven una **máquina de estados** (*state machine*): una lista cerrada de estados y, para cada uno, a cuáles se puede pasar. Tiene tres partes:

- Las **transiciones permitidas** (*transitions*): de `en_sitio` se puede pasar a `completada`, `fallida` o `suspendida`, y a nada más. De `asignada` no se puede saltar a `completada`.
- Las **guardas** (*guards*): condiciones extra para que una transición valga. Pasar a `fallida`, `suspendida` o `cancelada` exige un motivo, porque «fallida no es cancelada» y el motivo importa tanto como el estado.
- Los **efectos** (*effects*): lo que cada transición dispara. Completar una orden avisa al CRM, al OSS y al ERP; poner en camino avisa al CRM para el «va en camino» del capítulo anterior.

La regla de oro es que **las reglas viven en un solo lugar**. Si la app del técnico tiene sus propias reglas, la consola del despachador otras y la API otras, tarde o temprano no coinciden, y aparece la orden de Leonor: cerrada desde una pantalla que se saltaba un control. Por eso, en el código de ejemplo del curso, las reglas están en un solo archivo, `api/maquina.py`, y todos los demás lo usan: la API para aceptar o rechazar cada cambio, y el generador de datos para comprobar que cada historia simulada es posible.

*Sección con código.* Así se escriben, en Python, las transiciones y las guardas:

```
ESTADOS = ("creada", "agendada", "asignada", "en_camino", "en_sitio",
           "completada", "fallida", "cancelada", "suspendida")

TRANSICIONES = {
    "creada":     {"agendada", "cancelada"},
    "agendada":   {"agendada", "asignada", "cancelada", "suspendida"},
    "asignada":   {"asignada", "en_camino", "agendada", "cancelada", "suspendida"},
    "en_camino":  {"en_sitio", "asignada", "suspendida"},
    "en_sitio":   {"completada", "fallida", "suspendida"},
    "suspendida": {"agendada", "cancelada"},
    "fallida":    {"agendada", "cancelada"},
    "completada": set(),
    "cancelada":  set(),
}
PIDEN_MOTIVO = {"fallida", "cancelada", "suspendida"}

def verificar(actual, nuevo, motivo=None):
    if nuevo not in TRANSICIONES[actual]:
        raise TransicionProhibida(actual, nuevo)
    if nuevo in PIDEN_MOTIVO and not motivo:
        raise ValueError(f"para pasar a '{nuevo}' hace falta un motivo")
```

Dos detalles merecen una línea. `agendada → agendada` es reprogramar la cita y `asignada → asignada` es reasignar a otro técnico: no cambian de estado, pero son cambios que hay que guardar. Y `completada` y `cancelada` no tienen salida: son **estados finales** (*terminal states*). Si una orden completada resulta mal hecha, no se reabre; se crea otra, de garantía, que apunta a la primera, y así la reincidencia se puede contar.

*Diagrama: **La máquina de estados de la orden, como la ve el programa.** Arriba, el camino de todos los días: creada, agendada, asignada, en camino, en sitio y completada. Los bucles son reprogramar y reasignar; las flechas punteadas hacia atrás, el técnico que no llegó y vuelve a la cola o la orden que se queda sin técnico. Abajo, con borde cálido, los dos desvíos que exigen un motivo: suspendida, a la que se llega desde cuatro estados, y fallida, solo desde en sitio; las dos vuelven a la agenda o terminan en cancelada. Debajo de cada estado, a qué sistema le deja un mensaje en la bandeja de salida.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-2))

## La historia de cada orden: guardar los eventos y no solo el último estado

El problema de Leonor tenía una causa más profunda que una regla mal puesta: la base guardaba **solo el último estado**. Cuando una orden pasaba de `en_sitio` a `completada`, el valor viejo se perdía. Y con él, la respuesta a las preguntas que más importan después: cuánto tiempo estuvo en camino, cuántas veces se reprogramó, quién la reasignó y por qué.

La solución es guardar, además del estado actual, una fila por cada cambio en una tabla de **eventos** (*events*): la orden, el momento, el estado nuevo, quién lo movió y el motivo, si lo hubo. Las filas nunca se borran ni se modifican; solo se agregan. Una tabla así se llama **registro de solo agregar** (*append-only log*), y es la misma idea de la ficha de la clínica.

Así se ve la historia de la luz roja de Carmen en el archivo `datos/eventos.csv` del código del curso, la orden `OT-30165` que atendió Raúl el 21 de octubre:

```
orden,momento,estado,tecnico,motivo
OT-30165,2026-10-21 07:50,creada,,
OT-30165,2026-10-21 08:07,agendada,,
OT-30165,2026-10-21 08:23,asignada,T03,
OT-30165,2026-10-21 10:57,en_camino,T03,
OT-30165,2026-10-21 11:02,en_sitio,T03,
OT-30165,2026-10-21 11:55,completada,T03,
```

De esas seis filas salen casi todos los indicadores del capítulo [«Indicadores»](https://aaramirez.github.io/gestion-de-servicio-en-campo/15-indicadores.html): de creada a completada pasaron cuatro horas; el viaje duró cinco minutos; la reparación, 53. Y la orden de Leonor tendría respuesta en un segundo: si no hay fila `en_sitio`, la orden nunca pasó por ahí, y la máquina de estados no la habría dejado cerrar.

Guardar la historia tiene una ventaja más: el estado actual se puede **reconstruir** recorriendo los eventos en orden. Algunos sistemas llevan esa idea al extremo y no guardan el estado actual en ningún lado, solo los eventos; a ese estilo se le dice **fuente de eventos** (*event sourcing*). El núcleo de este capítulo es más modesto y más común: guarda las dos cosas, el estado actual para consultar rápido y los eventos para saber cómo se llegó ahí, y las escribe juntas, en la misma transacción.

## La API: crear, agendar, asignar, cerrar y consultar

La máquina de estados y las tablas necesitan una puerta para que los demás las usen: la app del técnico, la consola del despachador, el CRM, el OSS. Esa puerta es una **API** (*Application Programming Interface*, interfaz de programación de aplicaciones): un conjunto de direcciones web a las que otro programa manda pedidos y de las que recibe respuestas, casi siempre en **JSON** (*JavaScript Object Notation*), un formato de texto con llaves y comillas que cualquier lenguaje entiende. El diseño de APIs en general está en el curso [Backend y APIs](https://aaramirez.github.io/backend/temario.html); aquí importan cuatro decisiones propias de un FSM.

**Una dirección por intención, no por campo.** En lugar de dejar que cualquiera cambie el campo `estado` de una orden, la API ofrece acciones con nombre: crear, agendar, asignar, cambiar de estado, cerrar. Cada acción pasa por la máquina de estados.

**Errores que se entienden.** Cuando alguien intenta cerrar una orden que nunca pasó por `en_sitio`, la API no contesta «error 500»: contesta un código **409** (*Conflict*, conflicto), que en **HTTP** (*Hypertext Transfer Protocol*, protocolo de transferencia de hipertexto) quiere decir «tu pedido choca con el estado actual», y un mensaje que dice desde qué estado se puede ir a dónde. Si lo que falta es un dato, como el motivo de una fallida, contesta **422** (*Unprocessable Content*, contenido que no se puede procesar). La app del técnico muestra esos mensajes tal cual.

**El cierre trae todo junto.** Cerrar una instalación no es solo cambiar el estado: trae el serial instalado, la potencia, el código de cierre y las evidencias. La API valida todo eso antes de aceptar (sin serial no se cierra una instalación, como en el capítulo [«Cierre y códigos»](https://aaramirez.github.io/gestion-de-servicio-en-campo/10-cierre-y-codigos.html)) y lo guarda en la misma transacción que el cambio de estado.

**Consultar es barato; cambiar es cuidadoso.** Las consultas (la orden, su historia, las órdenes del día de un técnico) no cambian nada y se pueden repetir sin miedo. Los cambios pasan por la máquina, la historia y la bandeja de salida.

### Práctica (en la terminal): Levanta la API de órdenes y prueba las transiciones prohibidas

Vas a correr la API del código de ejemplo del curso, hecha con **FastAPI** (una biblioteca de Python para escribir APIs) y SQLite, recorrer una orden de punta a punta con un programa que le habla a la API y mirar qué contesta cuando alguien intenta saltarse un estado. Necesitas Python 3.11 o más nuevo y dos terminales. Si ya descargaste el código en un capítulo anterior, entra a la carpeta `fsm-ejemplo`, activa el entorno y salta a la línea de `uvicorn`.

```
# Windows (PowerShell)
curl.exe -L -o fsm-ejemplo.zip https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip
tar -xf fsm-ejemplo.zip
cd fsm-ejemplo
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn api.app:app --port 8000
# en la segunda terminal, dentro de fsm-ejemplo:
.venv\Scripts\Activate.ps1
python -m cap17.demo
python -m pytest cap17 -q

# macOS y Linux
curl -L -o fsm-ejemplo.zip https://aaramirez.github.io/gestion-de-servicio-en-campo/fsm-ejemplo.zip
unzip fsm-ejemplo.zip
cd fsm-ejemplo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn api.app:app --port 8000
# en la segunda terminal, dentro de fsm-ejemplo:
source .venv/bin/activate
python -m cap17.demo
python -m pytest cap17 -q
```

1. La primera terminal queda ocupada con la API. Abre `http://127.0.0.1:8000/docs` en el navegador: es la documentación que FastAPI arma sola, con un botón para probar cada dirección.
2. En la segunda terminal, `cap17.demo` crea una instalación en la casa 301 con una clave de idempotencia, la agenda, la asigna a Marta (`T02`) e intenta cerrarla sin que haya salido. Lee la respuesta de cada paso: el código HTTP y el JSON.
3. Mira los dos rechazos del medio y la historia que se imprime al final, con un renglón por cambio. Después mira la bandeja de salida: los mensajes para el CRM, el OSS y el ERP.
4. Desde `/docs`, abre `POST /ordenes`, crea una orden con el encabezado `Idempotency-Key` y mándala dos veces con la misma clave.
5. `pytest` corre las pruebas automáticas de la API; lee sus nombres en `cap17/test_api.py`. Al terminar, detén la API con Ctrl+C. La base queda en el archivo `fsm.db`, que puedes borrar.

**Qué observar:** cerrar una orden que nunca pasó por «en sitio» devuelve `409` con el error `transicion_prohibida`, un mensaje que dice desde qué estado se puede ir a dónde y la lista `permitidas`; la orden queda igual, en `asignada` y versión 3. Cerrar sin el serial devuelve `422` (`dato_faltante`), otra regla: la del cierre del capítulo 2. La historia guarda cada cambio con su estado anterior, y cada respuesta trae la `version`, que sube en uno por cambio. La bandeja tiene cinco mensajes: uno al agendar, uno al salir y tres al completar. Y la segunda creación con la misma clave contesta `200` en lugar de `201`, con `"repetida": true` y el mismo número de orden (las de la API empiezan en `OT-50001`): ninguna orden nueva.

## Publicar eventos: la cola de mensajes y la bandeja de salida

Cada cambio de estado tiene efectos fuera del FSM: el CRM avisa al cliente, el OSS activa el servicio, el ERP descuenta el material. Esos avisos viajan por una **cola de mensajes** (*message queue*) o un bus de eventos, que los guarda hasta que el destinatario los lee. El capítulo anterior mostró qué viaja; aquí importa cómo salen sin perderse.

El problema es sutil. Guardar el cambio en la base y publicar el aviso en la cola son dos operaciones en dos sistemas distintos, y no hay forma de hacerlas «a la vez». Si el FSM guarda y después publica, y el proceso se cae entre las dos, la orden queda completada y nadie se entera: el OSS no activa, el cliente no navega. Si publica y después guarda, y se cae entre las dos, el OSS activa un servicio de una orden que el FSM no tiene como completada. Y si la cola está caída justo en ese momento, el aviso se pierde igual.

La solución es el patrón de la **bandeja de salida** (*transactional outbox*). En la misma transacción en que se guardan el estado nuevo y el evento de la historia, se guarda una fila más en la tabla `bandeja`: «hay que avisarle al CRM que la orden `OT-30165` se completó». Las tres escrituras quedan juntas o no queda ninguna, porque las tres van a la misma base. Después, un proceso aparte, el **repartidor** o publicador (*relay*), lee la bandeja, publica en la cola lo que esté pendiente y lo marca como enviado. Si la cola está caída, el repartidor espera y reintenta; si el repartidor se cae a la mitad, al volver publica otra vez lo que no alcanzó a marcar.

El resultado es una garantía con un costo conocido: **cada aviso sale al menos una vez, nunca cero**, y a veces sale dos. De ese «a veces dos» se encarga la sección siguiente. El curso [Arquitectura de los sistemas de un telco, cap. 10](https://aaramirez.github.io/arquitectura-de-sistemas-telco/10-orquestacion-y-sagas.html) explica el patrón desde el mapa del operador; aquí está por dentro del FSM.

*Diagrama: **Un cierre con bandeja de salida, mensaje por mensaje.** Cinco participantes: la app del técnico, la API del FSM, la base SQLite, el repartidor y la cola de mensajes con el CRM detrás. En «pedir» (①), la app manda el cierre a `/ordenes/OT-…/transiciones`. En «guardar» (② a ④), dentro de una sola transacción, la API verifica la transición, actualiza la orden y su versión, agrega el evento a la historia y deja tres mensajes en la bandeja: para el CRM, el OSS y el ERP; si la transición está prohibida, contesta 409 y no guarda nada. En «responder» (⑤), la app recibe la confirmación: el técnico puede seguir. En «repartir» (⑥ a ⑧), el repartidor lee los pendientes, los publica y los marca como publicados. La línea punteada separa lo que el técnico espera de lo que pasa después, sin él.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-3))

Pruébalo cortando la cola a mitad de un día de cierres.

> **Laboratorio interactivo: Eventos perdidos**
>
> Jorge cierra seis órdenes seguidas. Mueve el momento en que se cae la cola de mensajes y cuánto tarda en volver, y elige si el FSM se reinicia justo después de guardar una orden. Compara qué recibe el CRM con la bandeja de salida y sin ella: avisos perdidos, avisos repetidos y clientes que nunca supieron que su orden se cerró.
>
> Se usa en la página: https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-lab-2

## Idempotencia: la misma orden enviada dos veces es una sola orden

Del otro lado pasa lo mismo, al revés. El ticket de la luz roja de Carmen le pide una visita al FSM. El FSM la crea y contesta, pero la respuesta se pierde en la red. El sistema de tickets no sabe si la orden se creó, espera unos segundos y **reintenta**. Si el FSM crea otra orden, Carmen tendrá dos visitas, Raúl irá dos veces o, peor, dos técnicos tocarán el mismo timbre.

La protección se llama **idempotencia** (*idempotency*): una operación es idempotente si hacerla dos veces deja todo igual que hacerla una. Para crear órdenes se logra con una **clave de idempotencia** (*idempotency key*): el que pide manda un identificador único de *esa intención*, y el FSM lo guarda junto con la orden que creó. Si llega otro pedido con la misma clave, el FSM no crea nada: devuelve la misma orden y la misma respuesta que la primera vez.

¿Qué sirve como clave? El identificador que ya numeró el dueño del pedido, el mismo del capítulo anterior: el número del ticket para una reparación, el de la orden de servicio y su paso para una instalación (`OS-77120`). En la API de la práctica viaja en el encabezado HTTP `Idempotency-Key`, el nombre que usan muchas APIs públicas. Dos detalles hacen la diferencia:

- **La clave se protege también en la base.** La API busca la clave antes de crear, pero si dos pedidos iguales llegan en el mismo milisegundo, los dos pueden no encontrarla. Por eso la columna `clave_idempotencia` tiene una **restricción de unicidad** (*UNIQUE*): la base rechaza la segunda inserción aunque el programa se haya equivocado.
- **La misma clave con datos distintos no es una repetición.** Si el ticket reintenta con la misma clave pero otra dirección, algo está mal del otro lado. La API del curso devuelve la primera orden sin mirar; una versión más estricta compararía los datos y contestaría con un error en lugar de adivinar cuál vale.

Lo mismo vale para los cambios de estado que manda la app del técnico, que reintenta cada vez que la señal va y viene, y para los avisos que recibe el CRM desde la bandeja de salida: cada mensaje lleva un identificador fijo y el que lo recibe recuerda los que ya procesó. El curso [Gestores de OLT, cap. 10](https://aaramirez.github.io/gestores-de-olt/10-tareas-idempotentes.html) muestra la otra forma de lograrla, la de pedir el estado final en lugar de la acción, aplicada a la OLT.

*Diagrama: **El ticket reintenta y el FSM crea una sola orden.** Tres participantes: el sistema de tickets, la API del FSM y su base. En «primer intento» (① a ③), el ticket pide la visita con su clave, la base guarda la orden junto con la clave y la API responde 201, pero la respuesta se pierde (la cruz). En «reintento» (④ a ⑥), el ticket repite el pedido con la misma clave; la API la encuentra en la base y devuelve la misma orden, con 200 y la marca «repetida». Abajo, la red de seguridad: si dos pedidos llegan a la vez, la restricción de unicidad de la base rechaza al segundo.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-4))

## Construir o comprar

Con las piezas a la vista, la pregunta de Fernando, el gerente de tecnología, es la de siempre: ¿esto se construye o se compra? El mercado tiene plataformas maduras. Entre las comerciales, como ejemplos públicos, **Salesforce Field Service**, **ServiceNow Field Service Management**, **Dynamics 365 Field Service** y **Oracle Field Service**. Entre las abiertas, **Odoo**, con su módulo de servicio en campo y los módulos comunitarios de la **OCA** (*Odoo Community Association*, asociación de la comunidad de Odoo), y **ERPNext**, con sus visitas de mantenimiento.

Todas traen las piezas de este capítulo: órdenes con estados, técnicos con habilidades y zonas, agenda y, las comerciales, despacho con mapa, optimización de rutas (a veces como módulo aparte) y app móvil sin conexión. Lo que ninguna trae es lo que Fibra Ejemplo sabe de su propia red:

- La integración con su OSS, su gestor de OLT y su ACS, con sus identificadores.
- La validación de la serie contra lo que ve la OLT y el umbral de aceptación de −24 dBm en la roseta.
- El catálogo de códigos de cierre y de causa, las reglas de garantía y el baremo de Cuadrillas del Valle.
- Las definiciones de los indicadores: qué ventana, qué criterio y qué exclusiones tiene la reincidencia.

Por eso la pregunta real no es «construir o comprar», sino **qué se compra y qué se construye siempre**. Comprar una plataforma ahorra años en las piezas genéricas; las reglas y las conexiones siguen siendo trabajo propio, y conviene escribirlas con el mismo cuidado de este capítulo: en un solo lugar, con historia y con eventos que no se pierden.

*Diagrama: **Construir o comprar, pieza por pieza.** Una fila por pieza del FSM y tres columnas: las plataformas comerciales, las abiertas y lo que el operador construye o configura siempre. Las cinco primeras filas (órdenes, técnicos, despacho, rutas y app sin conexión) las traen las plataformas, enteras o en parte. Las cinco de abajo (integraciones con la red, validación de la serie y la potencia, catálogo de códigos, reglas de garantía y baremo, e indicadores propios) están solo en la columna de lo propio: ningún producto sabe cómo es la red de Fibra Ejemplo.* ([ver el diagrama](https://aaramirez.github.io/gestion-de-servicio-en-campo/17-construir-el-nucleo.html#17-diagrama-6))

La mejor forma de entender qué trae una plataforma es leer su modelo de datos, y una abierta permite hacerlo sin instalar nada.

### Práctica (en el navegador): Lee el modelo de datos del FSM abierto de la OCA

Vas a leer en GitHub, sin instalar nada, el módulo `fieldservice` de la OCA, la base de los módulos comunitarios de servicio en campo de Odoo, y compararlo con las tablas de este capítulo. Los archivos son Python: no hace falta entenderlo todo, alcanza con buscar los nombres que se indican (Ctrl+F en el navegador). Usa la rama 17.0, la misma que cita el `README.md` del código del curso.

1. Abre la carpeta de modelos: [github.com/OCA/field-service/tree/17.0/fieldservice/models](https://github.com/OCA/field-service/tree/17.0/fieldservice/models). Cada archivo `fsm_*.py` es una tabla.
2. Abre `fsm_order.py`, la orden. Busca `_name = "fsm.order"` y, debajo, los campos: `stage_id` (la etapa), `person_id` (el técnico asignado), `location_id` (el lugar), `request_early` y `request_late` (la ventana que pidió el cliente), `scheduled_date_start` y, por otro lado, `date_start` y `date_end` (lo agendado y lo real). Busca también `_inherit = ["mail.thread", ...]` y la palabra `tracking`.
3. En el mismo archivo, busca `def write` y `def action_complete`, y lee qué hacen con la etapa «completada».
4. Abre `fsm_stage.py` y el archivo de datos [fsm_stage.xml](https://github.com/OCA/field-service/blob/17.0/fieldservice/data/fsm_stage.xml): ¿qué etapas trae el módulo y cuáles tienen `is_closed`?
5. Abre `fsm_location.py` y `fsm_person.py`: busca `fsm_parent_id` en el lugar y `category_ids` y `territory_ids` en el técnico.
6. Vuelve a la [raíz del repositorio](https://github.com/OCA/field-service/tree/17.0) y mira los nombres de los otros módulos: `fieldservice_skill`, `fieldservice_stock`, `fieldservice_route`, `fieldservice_stage_validation`.

**Qué observar:** la orden, el lugar, el técnico y las etapas ya están resueltos, y en algunas cosas mejor que en el ejemplo del curso: los lugares se anidan (`fsm_parent_id`, un edificio con sus departamentos) y el técnico tiene zonas (`territory_ids`). Las etapas, en cambio, son una lista libre ordenada por `sequence`, y el módulo trae solo tres: *New*, *Completed* y *Cancelled*, las dos últimas con `is_closed`. No hay una tabla de transiciones permitidas: la única guarda es que «completada» no se puede elegir arrastrando la tarjeta en el tablero, solo con el botón que llama a `action_complete` (el `write` lo revisa con el campo `is_button`). Una orden puede pasar de cualquier etapa a cualquier otra; para algo como el 409 de este capítulo habría que agregar código, y `fieldservice_stage_validation` solo exige que ciertos campos estén llenos en cada etapa. La historia existe, pero de otra forma: `mail.thread` con `tracking=True` deja un mensaje por cada cambio de etapa en el historial de la orden, pensado para que lo lean personas, no como una tabla de eventos para calcular indicadores. Y no hay bandeja de salida ni clave de idempotencia: las integraciones con el CRM, el OSS o la OLT son trabajo propio, como dice la última columna de la figura. Las habilidades, el stock y las rutas vienen en módulos aparte.

> **Un caso real.** Un operador FTTH de la región compró una plataforma de servicio en campo reconocida y la puso en marcha en pocos meses. Al año, el equipo de sistemas mantenía una capa de integraciones más grande que la plataforma misma: cada sistema vecino tenía su conector, cada conector su copia de las reglas de la orden, y los cierres que fallaban a mitad de camino se arreglaban a mano cada mañana. El cambio que más ayudó no fue técnico al principio: fue decidir que las reglas de la orden vivían solo en la plataforma y que todo lo demás publicaba y escuchaba eventos con un identificador común, con una bandeja de salida en cada conector. La lección: comprar la plataforma resolvió las pantallas; el núcleo confiable hubo que construirlo igual.

> **En la práctica.** Si supervisas campo y te cuesta probar qué pasó con una orden, pide ver su historia de eventos, no solo su estado: si el sistema no la guarda, ese es el primer pedido de mejora. Si despachas y una orden «no se deja cerrar», el mensaje de error dice desde qué estado se puede ir a dónde: casi siempre falta marcar en camino o en sitio. Si trabajas en sistemas y vas a conectar algo al FSM, pregunta tres cosas antes de escribir código: qué clave de idempotencia vas a mandar, cómo te enteras de los cambios (eventos, no consultas cada cinco minutos) y qué pasa con tus avisos si tu proceso se cae a la mitad.

Lo que te llevas: **la orden es una máquina de estados con historia: las reglas viven en un solo lugar y cada cambio sale como evento.** Las tablas guardan lo que pasó y no solo cómo quedó, la API no deja hacer lo que la máquina prohíbe, la bandeja de salida garantiza que ningún aviso se pierda y la idempotencia, que ninguno se duplique.

### Pruébate

- **¿Por qué no alcanza con guardar el estado actual de una orden?**
  Respuesta: Porque se pierde cómo se llegó a él: cuánto estuvo en cada estado, cuántas veces se reprogramó, quién la movió y por qué. La historia de eventos responde esas preguntas y permite calcular los indicadores.
- **¿Qué diferencia hay entre una transición, una guarda y un efecto?**
  Respuesta: La transición dice a qué estados se puede pasar desde uno dado; la guarda es una condición extra para que valga, como exigir un motivo para fallida; el efecto es lo que dispara, como el aviso al CRM al completar.
- **¿Qué responde la API si alguien intenta pasar una orden de asignada a completada?**
  Respuesta: Un 409 (conflicto) con un mensaje que dice que desde asignada solo se puede ir a asignada, en camino, agendada, cancelada o suspendida. No guarda nada.
- **¿Qué problema resuelve la bandeja de salida y qué costo tiene?**
  Respuesta: Resuelve que un aviso se pierda si el proceso se cae entre guardar el cambio y publicarlo, o si la cola está caída. El costo es que un aviso puede salir dos veces, y por eso el que lo recibe tiene que reconocer los repetidos.
- **El ticket reintenta un pedido de visita con la misma clave pero con otra dirección. ¿Qué debería hacer el FSM?**
  Respuesta: Rechazarlo con un error: la misma clave con datos distintos no es una repetición, es una inconsistencia del otro lado.
- **¿Por qué una orden completada no se reabre si el trabajo quedó mal?**
  Respuesta: Porque completada es un estado final: se crea una orden nueva, de garantía, que apunta a la primera. Así se conserva la historia y la reincidencia se puede contar.

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué significan las letras de ACID en una base de datos y cuál de ellas es la que hace funcionar la bandeja de salida?
   Pista: busca «propiedades ACID transacciones».
2. ¿Qué es la captura de cambios de datos (CDC) y cómo puede reemplazar al repartidor de la bandeja de salida?
   Pista: busca «change data capture outbox Debezium».
3. ¿Qué diferencia hay entre los métodos HTTP PUT, PATCH y POST respecto de la idempotencia?
   Pista: busca «métodos HTTP idempotentes [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)».
4. ¿Qué es el control de concurrencia optimista y cómo evita que dos personas cambien la misma orden a la vez sin darse cuenta?
   Pista: busca «optimistic locking version column».
5. ¿Qué licencia tienen los módulos de la OCA y qué obliga a hacer si se modifican y se ofrecen como servicio?
   Pista: busca «licencia AGPL-3.0».

### Para saber más

- [El patrón de bandeja de salida transaccional (microservices.io, inglés)](https://microservices.io/patterns/data/transactional-outbox.html) · referencia
- [Documentación de FastAPI (inglés)](https://fastapi.tiangolo.com/) · referencia
- [Módulos de servicio en campo de la OCA en GitHub (inglés)](https://github.com/OCA/field-service) · código
- [Orquestación y sagas, capítulo 10 de Arquitectura de los sistemas de un telco](https://aaramirez.github.io/arquitectura-de-sistemas-telco/10-orquestacion-y-sagas.html) · lectura
- [Tareas idempotentes, capítulo 10 de Gestores de OLT](https://aaramirez.github.io/gestores-de-olt/10-tareas-idempotentes.html) · lectura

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
