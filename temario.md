---
titulo: "Tabla de contenido"
curso: "Gestión de servicio en campo: órdenes, técnicos y calidad"
url: https://aaramirez.github.io/gestion-de-servicio-en-campo/temario.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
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
