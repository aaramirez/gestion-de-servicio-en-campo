# fsm-ejemplo

El código de ejemplo del curso **«Gestión de servicio en campo: órdenes, técnicos y calidad»**. Tiene tres partes:

- **`datos/`**: dos meses inventados de Fibra Ejemplo en el barrio Las Acacias (octubre y noviembre de 2026): casas, técnicos, órdenes con su historia de estados, mediciones, el stock de tres camionetas y la auditoría de fotos. Los genera `datos/generar_datos.py` con una semilla fija.
- **`modelo/`** y **`api/`**: un FSM pequeño de verdad: los tipos de orden como `dataclasses` con su validador (capítulo 02) y una API con FastAPI y SQLite que guarda la máquina de estados de la orden, su historia, la bandeja de salida y la idempotencia (capítulo 17).
- **`capNN/`**: la solución de la práctica de cada capítulo.

Todo corre en tu computadora: no hace falta Docker ni ningún servidor de base de datos. Este README es la referencia: si un capítulo y este archivo no coinciden, manda este archivo.

```
fsm-ejemplo/
  README.md            este archivo
  requirements.txt     pandas, ortools, fastapi, uvicorn, httpx, pytest
  pytest.ini
  comun.py             rutas, lectura de los CSV, la grilla del barrio, distancias y turnos
  datos/
    generar_datos.py   genera todos los CSV (solo usa la biblioteca estándar de Python)
    casas.csv  tecnicos.csv  ordenes.csv  eventos.csv  mediciones.csv
    cargas.csv  consumos.csv  conteo.csv  auditorias.csv
  modelo/
    tipos.py           un tipo de orden por dataclass: campos, habilidad, duración y quién paga
    validador.py       valida una fila de un CSV de órdenes
  api/
    maquina.py         la máquina de estados: estados, transiciones permitidas, motivos y efectos
    db.py              las tablas SQLite: ordenes, eventos, bandeja
    app.py             la API (FastAPI)
  cap02/  validar.py, ordenes_para_validar.csv
  cap04/  cupos.py
  cap05/  asignador.py
  cap06/  rutas.py
  cap08/  mediciones.py
  cap09/  conciliar.py
  cap11/  muestreo.py
  cap12/  garantias.py, test_garantias.py
  cap13/  reincidencias.py
  cap14/  pareto.py
  cap15/  indicadores.py
  cap17/  demo.py, test_api.py
  cap18/  sincronizar.py, test_sincronizar.py
```

## Instalación

Necesitas **Python 3.11 o más nuevo**. Descomprime `fsm-ejemplo.zip`, abre una terminal en la carpeta `fsm-ejemplo` y crea un entorno virtual. **Todos los comandos de este README se corren desde esa carpeta y con el entorno activado.**

Windows (PowerShell):

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Si PowerShell no deja activar el entorno, corre una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. En la consola clásica (cmd) se activa con `.venv\Scripts\activate.bat`.

macOS y Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Comprueba que todo quedó bien corriendo las pruebas (tardan unos 20 segundos):

```
python -m pytest -q
```

Tienen que salir `31 passed`.

## Los datos

Los CSV ya vienen generados. Si los borras o los cambias, se vuelven a crear iguales con:

```
python datos/generar_datos.py
```

La semilla es fija: en cualquier computadora salen exactamente los mismos archivos y las mismas cifras de este README. Las coordenadas son ficticias (el barrio está dibujado cerca de la latitud 0 y la longitud 0, en medio del mar, a propósito). Las fechas van en formato `AAAA-MM-DD HH:MM`.

### El escenario

- **Las Acacias**: 512 casas en 32 manzanas de 16, cada una con su caja `NAP-ACA-NN` (NN es la manzana). La casa 214 está en la manzana 14. Dos zonas de despacho: **ACA-1** (manzanas 1 a 16) y **ACA-2** (17 a 32). Las camionetas salen de la central Norte, unos 3 km al norte del barrio.
- El 1 de octubre hay **183 clientes**, con ONT de tres modelos inventados: **A-210** (marca A), **B-310** (marca B) y **C-120** (marca C). En los dos meses se hacen unas 175 instalaciones.
- **Ocho técnicos**: seis de Fibra Ejemplo y las dos cuadrillas del contratista **Cuadrillas del Valle**.

| id | nombre | empresa | habilidades | zona | turno |
|---|---|---|---|---|---|
| T01 | Jorge | Fibra Ejemplo | instalacion, reparacion, factibilidad | ACA-1 | lun-vie 08:00-17:00 |
| T02 | Marta | Fibra Ejemplo | instalacion, reparacion | ACA-2 | lun-vie 08:00-17:00 |
| T03 | Raúl | Fibra Ejemplo | reparacion, retiro | ACA-1 y ACA-2 | lun-vie 08:00-17:00 |
| T04 | Camila | Fibra Ejemplo | instalacion, reparacion, retiro | ACA-1 | mar-sab 08:00-17:00 |
| T05 | Ernesto | Fibra Ejemplo | reparacion, planta_externa | ACA-1 y ACA-2 | lun-vie 08:00-17:00 |
| T06 | Lorena | Fibra Ejemplo | instalacion, factibilidad | ACA-2 | mar-sab 08:00-17:00 |
| T07 | Hugo | Cuadrillas del Valle | instalacion, reparacion, retiro | ACA-2 | lun-sab 07:00-16:00 |
| T08 | Ramón | Cuadrillas del Valle | instalacion, planta_externa | ACA-1 y ACA-2 | lun-sab 07:00-16:00 |

Lo que está sembrado a propósito, para que las prácticas tengan algo que encontrar:

- **Martes 10 de noviembre, el día típico**: 20 instalaciones, 8 reparaciones y 2 retiros (de `OT-30317` a `OT-30411`), con la asignación manual del despachador: una instalación fuera de zona y una franja recargada.
- **Domingo 1 de noviembre, de 3:12 a 8:52**: cae la tarjeta 5 de `OLT-NORTE-1` (problema `PS-3108`). Entran 30 reparaciones (de `OT-30271` a `OT-30301`, causa `RED-AVERIA-MASIVA`): 8 se cancelan solas cuando vuelve la tarjeta y 22 se visitan el lunes porque la ONT quedó colgada. Muchas caen en casas que Raúl reparó en octubre.
- **Hugo** deja conectores sucios: sus clientes vuelven en 1 a 6 días y varias de sus instalaciones cierran con potencia baja.
- **Lorena** configura mal el Wi-Fi y mide la velocidad por Wi-Fi: sus instalaciones vuelven a los 9 a 27 días.
- **La caja `NAP-ACA-22`** tiene humedad hasta que Ernesto la cambia el 24 de noviembre (preventivo `OT-30504`).
- **La ONT C-120** falla más que las otras, y **Ernesto** suele reiniciarla en lugar de cambiarla.
- **Inventario**: Hugo teclea mal tres seriales (dos caracteres cambiados de lugar, como en la casa 231) y Jorge cambia una ONT sin registrar la que retira.
- **La luz roja de Carmen** (casa 214, ONT `EJMP0002D214`, instalada el 5 de diciembre de 2025): reparación `OT-30165` del 21 de octubre, un latiguillo pisado (`CASA-LATIGUILLO-DANADO`).
- Las casas que ya usan otros cursos (la de Elena, la 14 con la ONT `EJMP0001A2B3`; la 231; la 118 de Héctor y las demás de la ficha) están en `casas.csv` con su serial, pero no reciben órdenes, salvo la de Carmen.

### Qué hay en cada archivo

**`casas.csv`** (512 filas, el estado al 1 de octubre): `casa, manzana, calle, lat, lon, nap, zona, serial_ont, modelo_ont, plan_mbps, instalada, instalo`. Las casas sin cliente tienen vacías las columnas de la ONT. `instalo` es el técnico que la instaló.

**`tecnicos.csv`** (8 filas): `id, nombre, empresa, habilidades, zona, turno`. Las habilidades y las zonas van separadas por `;`. El turno se lee así: `lun-vie 08:00-17:00`.

**`ordenes.csv`** (597 filas): `orden, tipo, casa, creada, ventana_inicio, ventana_fin, prioridad, habilidad, tecnico, estado_final, codigo_cierre, codigo_causa, serial_instalado, serial_retirado, nap, modelo_ont`.

- `tipo`: `instalacion` (190), `reparacion` (297), `garantia` (16), `traslado` (3), `cambio_equipo` (16), `cambio_plan` (13), `preventivo` (19), `retiro` (28) y `visita_comercial` (15). Una reparación que llega dentro de los 30 días de la instalación se abre como `garantia`.
- `ventana_inicio` y `ventana_fin`: la cita de la **última** visita (franjas de 8 a 11, de 11 a 14 y de 14 a 17). El preventivo no tiene cita ni casa: tiene `nap`.
- `estado_final`: 557 `completada`, 21 `cancelada` y 19 abiertas al 30 de noviembre (`agendada` o `asignada`): el backlog.
- `codigo_cierre`: `COMPLETADA`, `COMPLETADA_SIN_FALLA`, `CANCELADA_CLIENTE`, `CANCELADA_AVERIA_MASIVA`, `CANCELADA_DOS_AUSENCIAS`, `EQUIPO_NO_RECUPERADO`.
- `codigo_causa` (reparaciones, garantías y el preventivo de la `NAP-ACA-22`): `EQUIPO-ONT-FALLA`, `EQUIPO-ONT-ALIMENTACION`, `INST-CONECTOR-SUCIO`, `INST-ACOMETIDA-MAL-FIJADA`, `INST-WIFI-CONFIG`, `CASA-LATIGUILLO-DANADO`, `CASA-SIN-ENERGIA`, `RED-CORTE-ACOMETIDA`, `RED-NAP-HUMEDAD`, `RED-AVERIA-MASIVA`, `SIN-FALLA`.
- `nap` (la caja de la manzana) y `modelo_ont` (el modelo de ONT de la casa cuando se hizo la orden) sirven para el Pareto del capítulo 14.
- Los seriales nuevos de este curso empiezan por `EJMP0004` (marca A), `EJMP0005` (marca B) y `EJMP0006` (marca C).

**`eventos.csv`** (3718 filas): `orden, momento, estado, tecnico, motivo`. La historia completa de cada orden, un estado por fila: `creada`, `agendada`, `asignada`, `en_camino`, `en_sitio`, `completada`, `fallida`, `suspendida`, `cancelada`. Toda historia respeta las transiciones de `api/maquina.py`. `motivo` explica los saltos: `CLIENTE_AUSENTE` (24 visitas fallidas), `SIN_ACCESO`, `FALTA_MATERIAL`, `REPROGRAMADA_CLIENTE`, `REASIGNADA`, `NUEVA_VISITA`, `AGRUPADA_PS-3108` y los de cancelación.

**`mediciones.csv`** (177 filas, una por instalación o traslado completado): `orden, potencia_dbm, velocidad_mbps, medio, plan_mbps`. `medio` es `cable` o `wifi`.

**`cargas.csv`, `consumos.csv` y `conteo.csv`**: el stock de noviembre de las camionetas de Jorge (T01), Marta (T02) y Hugo (T07).

- `cargas.csv` (138 filas): `fecha, tecnico, material, serial, cantidad`. Una carga inicial el lunes 2 y recargas cada lunes.
- `consumos.csv` (299 filas): `fecha, orden, tecnico, material, serial, cantidad, movimiento`. `movimiento` es `consumo` (sale de la camioneta) o `retiro` (una ONT recuperada que entra a la camioneta).
- `conteo.csv` (45 filas): `fecha, tecnico, material, serial, cantidad`. El conteo físico del 30 de noviembre.
- Materiales: `ont` (con serial, una fila por equipo), `conector_sc_apc`, `cable_acometida_m` (metros), `roseta` y `grapa`.

**`auditorias.csv`** (540 filas): `orden, tecnico, empresa, semana, resultado, motivo`. La revisión de fotos de **todas** las órdenes completadas (en la vida real se revisa solo una muestra; aquí está completa para poder comparar formas de sortear). `semana` es el lunes de la semana del cierre; `resultado` es `aprobada` (496) o `rechazada` (44).

## Capítulo 02: los tipos de orden

**Práctica:** con Python y `dataclasses`, modela los tipos de orden de Fibra Ejemplo con sus campos obligatorios y valida un archivo de órdenes de ejemplo.

El modelo está en `modelo/tipos.py` (un tipo por clase, con sus reglas como atributos de clase) y el validador en `modelo/validador.py`.

```
python -m cap02.validar --tipos
python -m cap02.validar
python -m cap02.validar datos/ordenes.csv
```

**Qué observar:** de las 16 órdenes de `cap02/ordenes_para_validar.csv` se aceptan 4 y se rechazan 12, cada una con su motivo: una instalación completada sin `serial_instalado`, una reparación cerrada sin `codigo_causa`, un retiro y un cambio de equipo sin `serial_retirado`, un preventivo sin `nap`, una instalación sin `casa`, una ventana que termina antes de empezar, una habilidad que no corresponde al tipo, un serial con formato inválido, la casa 520 (no existe), la prioridad `media` y el tipo `mudanza`. Las 597 órdenes de `datos/ordenes.csv` pasan todas. Prueba a agregar un tipo nuevo (por ejemplo, una visita de seguridad) en `modelo/tipos.py`.

## Capítulo 04: agenda y capacidad

**Práctica:** con Python, calcula los cupos de una semana a partir del turno de cada técnico, sus habilidades y la duración media de cada tipo de orden.

```
python -m cap04.cupos
python -m cap04.cupos --crecimiento 2
python -m cap04.cupos --reserva 0.30
```

**Qué observar:** en la semana del 16 de noviembre, la combinación más cerca de agotarse es **ACA-1, instalación, el lunes 16**: 3 instalaciones pedidas para 6 cupos (50 %), porque ese día Camila no trabaja (su turno es de martes a sábado) y solo quedan Jorge y Ramón, que reparte su tiempo entre las dos zonas. Le siguen ACA-2 instalación el lunes (40 %) y ACA-1 reparación el sábado (33 %). Con `--crecimiento 2` (una campaña de ventas que duplica la demanda), ACA-1 instalación del lunes se queda sin cupos (6 de 6). Sube la reserva para urgencias y mira cómo bajan todos los cupos.

## Capítulo 05: asignación y despacho

**Práctica:** escribe en Python un asignador por reglas (habilidad, zona y carga) y compáralo con la asignación manual de un día de ejemplo.

```
python -m cap05.asignador
python -m cap05.asignador --dia 2026-11-17
```

**Qué observar:** el martes 10 de noviembre (30 órdenes), el asignador cambia de técnico 17 de las 30. La asignación manual tenía una orden fuera de la zona del técnico (Camila con una instalación en ACA-2) y una franja con más trabajo del que cabe (Lorena con tres instalaciones de 8 a 11). El asignador deja **2 instalaciones de ACA-2 a las 8:00 sin asignar por la regla «cupo en la franja»**: las reparaciones, que tienen prioridad alta, se repartieron primero y ocuparon las mañanas. Prueba a cambiar el orden de las reglas o la capacidad por franja (`CAP_FRANJA`).

## Capítulo 06: rutas

**Práctica:** con OR-Tools, resuelve el ruteo de cuatro técnicos y treinta visitas con ventanas de tiempo y duraciones por tipo de orden.

```
python -m cap06.rutas
python -m cap06.rutas --rutas
python -m cap06.rutas --tecnicos 6 --segundos 1 5
```

Usa las 30 visitas del martes 10 de noviembre y los técnicos Jorge, Marta, Hugo y Ramón (solo Hugo puede hacer retiros y Ramón no repara). Una visita que no cabe se deja afuera pagando una multa: eso es una cita incumplida.

**Qué observar:** con cuatro técnicos quedan unas **5 citas incumplidas** por más tiempo que le des al solver; la búsqueda local solo baja los kilómetros (de 30,1 km con la primera solución a 29,6 km). Con más tiempo a veces recupera una cita a cambio de manejar un poco más. El día típico se hizo con ocho técnicos: con `--tecnicos 6` ya no queda ninguna afuera (unos 43 km, porque cada técnico más es otro viaje de 3 km de ida y otro de vuelta a la central). Las cifras pueden variar un poco en tu computadora, porque la búsqueda depende del tiempo de reloj. Para simplificar, no hay almuerzo ni regreso a la bodega a media mañana: piensa qué cambiaría si los hubiera.

## Capítulo 08: medir y activar

**Práctica:** con Python, recibe un archivo de mediciones de cierre (potencia y velocidad) y marca las instalaciones fuera de umbral con su motivo.

El umbral de aceptación de Fibra Ejemplo es **-24 dBm medidos en la roseta** (la ONT clase B+ funciona hasta -27, pero el margen se guarda), y la velocidad tiene que llegar al 90 % del plan **medida por cable**.

```
python -m cap08.mediciones
python -m cap08.mediciones --umbral -25
```

**Qué observar:** de 177 instalaciones y traslados, 34 quedan fuera de umbral. Solo 6 fallan por potencia (todas de Hugo, por los conectores sucios), mientras que **28 pasan por potencia pero fallan la velocidad medida por Wi-Fi** (11 del plan de 200 Mbps y 17 del de 500): no prueban que la instalación esté mal, prueban que se midió mal. Ninguna falla por velocidad medida por cable. Lorena y Hugo son los que más miden por Wi-Fi.

## Capítulo 09: inventario en campo

**Práctica:** con `pandas`, concilia el stock teórico de tres camionetas (cargas menos consumos más retiros) con un conteo físico de ejemplo.

```
python -m cap09.conciliar
```

**Qué observar:** la diferencia que se repite es la de **Hugo: tres seriales mal tecleados**. Cada uno aparece como un par: un serial «consumido sin cargar» (el que se tecleó, por ejemplo `EJMP0006B1C5`) y otro que «falta en la camioneta» (el verdadero, `EJMP0006B15C`), con los mismos caracteres en otro orden, como el error de la casa 231. Jorge tiene una ONT que «sobra en la camioneta»: la retiró en la orden `OT-30487` sin registrar el serial. En el material a granel hay mermas chicas (cable, grapas, seis conectores y una roseta de Marta).

## Capítulo 11: auditoría de calidad

**Práctica:** con Python, sortea la muestra de auditoría semanal por contratista con más peso a los que tuvieron rechazos.

```
python -m cap11.muestreo
python -m cap11.muestreo --semana 2026-11-23 --muestra 15
```

Cada cuadrilla es un técnico (Hugo y Ramón son las dos cuadrillas de Cuadrillas del Valle). El peso de cada cuadrilla sale de sus rechazos en las semanas anteriores: (rechazos + 1) / (revisadas + 2).

**Qué observar:** en la semana del 16 de noviembre hay 53 órdenes completadas y 5 con error (3 de Hugo y 2 de Ramón). Revisando 20, el sorteo parejo encuentra en promedio **1,9 errores** y el sorteo con peso, **3,2**, con el mismo esfuerzo. Con el sorteo parejo, el 9 % de las semanas no encuentra ninguno. El sorteo con peso revisa el doble de órdenes de Hugo (6,1 contra 3,0), que venía con una tasa de rechazo del 23 %.

## Capítulo 12: garantías

**Práctica:** escribe en Python las reglas de garantía de Fibra Ejemplo (equipo y mano de obra) y pruébalas con pytest sobre casos límite.

Las reglas (en `cap12/garantias.py`): mano de obra 30 días si la causa es de la instalación (`INST-*`), y paga quien instaló; equipo 365 días si la causa es del equipo (`EQUIPO-*`), y paga el fabricante por RMA; sin garantía el daño en la casa del cliente, la red o sin falla; sin fecha de instalación paga el operador. El día de la instalación es el día 0.

```
python -m pytest cap12 -v
python -m cap12.garantias
```

**Qué observar:** el día 30 todavía está en garantía y el 31 ya no (`test_el_dia_30_todavia_esta_en_garantia` y `test_el_dia_31_ya_no`). Como se cuentan días y no fechas, en un año bisiesto el día 365 puede caer el 29 de febrero. En los datos de noviembre hay siete reparaciones por causas de instalación que llegan **los días 31 y 32**: por uno o dos días, las paga Fibra Ejemplo y no el contratista. Además, 29 reparaciones se abrieron como `reparacion` aunque la regla del equipo dice que las paga el fabricante: sin las reglas, el operador las habría pagado.

## Capítulo 13: reincidencias

**Práctica:** con un historial simulado de órdenes de Fibra Ejemplo, calcula en Python con `pandas` la reincidencia de reparación y la falla temprana de instalación por técnico y por zona.

La definición está escrita al principio de `cap13/reincidencias.py`: base = órdenes completadas en octubre (así la ventana de 30 días se ve entera), vuelve = otra reparación no cancelada en la misma casa dentro de la ventana contada desde el cierre, atribuida al técnico que cerró la primera, excluyendo la avería masiva y el daño del cliente.

```
python -m cap13.reincidencias
python -m cap13.reincidencias --criterio misma
```

**Qué observar:**

- La reincidencia de reparación pasa de 10,6 % a 7 días a 16,3 % a 15 y 24,4 % a 30. La falla temprana de instalación, de 3,7 % a 11,0 %.
- **8 técnicos cambian de puesto** al pasar de 7 a 30 días (3 de 6 en reparación y 5 de 6 en instalación). A 7 días, el peor instalador es Hugo (sus conectores fallan enseguida); a 30 días, **Lorena** pasa del 3.º al 1.º puesto (su Wi-Fi falla a las semanas). En reparación, Ernesto sube del 4.º al 3.º.
- Por zona, ACA-2 reincide mucho más (34,1 % en reparación contra 4,9 % en ACA-1): ahí está la caja `NAP-ACA-22`.
- **La avería masiva ensucia**: sin excluirla aparecen 20 reincidencias falsas y **Raúl pasa del 6.º puesto (3,1 %) al 2.º (43,8 %)**, sin haber hecho nada mal.
- Con `--criterio misma`, la tasa a 30 días baja a 12,2 % y la avería masiva ya no ensucia (su causa es distinta), pero se esconden las visitas repetidas por otra causa.

## Capítulo 14: causa raíz

**Práctica:** con `pandas`, cruza las reincidencias con el modelo de equipo y la caja de manzana, y genera un Pareto de causas.

```
python -m cap14.pareto
```

Usa la definición del capítulo 13 a 30 días, con los dos meses de base para tener más casos.

**Qué observar:** de 61 visitas repetidas, la primera causa es **`EQUIPO-ONT-FALLA`** (34 %, **un equipo**), seguida de `RED-NAP-HUMEDAD` (30 %, **un lugar**: 18 de las 61 vuelven a la `NAP-ACA-22`) e `INST-CONECTOR-SUCIO` (23 %, **una persona**: 13 de las 14 son de Hugo). Dos causas explican la mitad. Contar por modelo engaña: la A-210 tiene más reincidencias porque hay más; por cada 100 ONT en la calle, las fallas de equipo son 21,9 en la C-120 contra 5,6 en la B-310 y 1,9 en la A-210, y 14 de las 21 fallas de equipo que vuelven son de una C-120. En la tabla de causa contra técnico, Ernesto es el que más fallas de equipo ve volver (6 de 21): reinicia la C-120 en lugar de cambiarla.

## Capítulo 15: indicadores

**Práctica:** con `pandas`, calcula los indicadores de un mes a partir de las órdenes y sus eventos de estado, y arma un tablero simple.

Horas corridas: las del reloj. Horas hábiles: de lunes a sábado, de 8:00 a 18:00. El SLA es el mismo número con los dos relojes: instalación en 120 horas (5 días) y reparación en 24 horas.

```
python -m cap15.indicadores
python -m cap15.indicadores --html tablero.html
```

**Qué observar:** el que más cambia es el **SLA de reparación: 61,9 % en horas corridas y 97,7 % en horas hábiles** (la mediana baja de 18,6 a 5,1 horas), porque muchos reclamos entran de noche y el domingo. La instalación pasa de 74,7 % a 100 %. El resto del mes de noviembre: cumplimiento de cita 92,8 %, resueltas en la primera visita 93,0 %, costo medio por orden US$ 51,68 (costos inventados), y un backlog que salta a 47 órdenes la primera semana (la avería masiva) y baja a 19 el 30 de noviembre. En el tablero por zona, ACA-2 tiene peor SLA y mucha más reincidencia. Con `--html` el tablero se guarda como página (`tablero.html`, ábrela con el navegador).

## Capítulo 17: construir el núcleo

### La API de órdenes

**Práctica:** con FastAPI y SQLite, construye la API de órdenes con la máquina de estados y la historia de eventos, y prueba las transiciones prohibidas.

La máquina de estados está en `api/maquina.py` (la usan la API y el generador de datos), las tablas en `api/db.py` y la API en `api/app.py`. La base es el archivo `fsm.db` en la carpeta donde corres la API (o el que diga la variable `FSM_DB`); bórralo para empezar de cero.

En una terminal, levanta la API (Ctrl+C la apaga):

```
python -m uvicorn api.app:app --port 8000
```

Abre http://127.0.0.1:8000/docs para probarla desde el navegador. En otra terminal, con el entorno activado:

```
python -m cap17.demo
python -m pytest cap17 -v
```

| Método y ruta | Qué hace |
|---|---|
| `POST /ordenes` | crea una orden (valida con el validador del capítulo 02); con el encabezado `Idempotency-Key`, la misma orden enviada dos veces es una sola |
| `GET /ordenes`, `GET /ordenes/{orden}` | lista (filtros `estado` y `tecnico`) y consulta |
| `POST /ordenes/{orden}/transiciones` | cambia el estado: `{"estado": "en_sitio", "tecnico": "T02"}`; acepta `Idempotency-Key`, `version_esperada`, `motivo`, seriales y códigos |
| `GET /ordenes/{orden}/eventos` | la historia de la orden |
| `GET /bandeja`, `POST /bandeja/publicar` | la bandeja de salida (los mensajes para el CRM, el OSS y el ERP) y el publicador simulado |

Las respuestas de error: **409** `transicion_prohibida` (con el estado actual y las transiciones permitidas), **409** `conflicto_de_version`, **409** `orden_reasignada` (un técnico mueve una orden asignada a otro), **422** `dato_faltante` (por ejemplo, cerrar una instalación sin serial o una visita fallida sin motivo) y **422** `orden_invalida`. Las órdenes de la API se numeran desde `OT-50001`.

**Qué observar:** al cerrar una orden que nunca pasó por «en sitio», la API responde **409** con `"error": "transicion_prohibida"`, `"estado_actual": "asignada"` y la lista de lo permitido desde ahí (`agendada, asignada, cancelada, en_camino, suspendida`); la orden no cambia y no se guarda ningún evento. Al cerrar sin serial responde 422. Cuando por fin se cierra bien, la historia tiene seis eventos y la bandeja de salida tiene los cinco mensajes que disparó: `cita_confirmada` y `tecnico_en_camino` para el CRM, y `orden_completada`, `resultado_de_campo` y `consumo_de_materiales` para el CRM, el OSS y el ERP. Todo se guarda en la misma transacción que el cambio de estado.

### Leer el módulo de servicio en campo de la OCA

**Práctica:** lee en GitHub el modelo de datos del módulo abierto de servicio en campo de la OCA para Odoo (`fieldservice`: órdenes, ubicaciones, trabajadores y etapas), sin instalar nada, y compáralo con tus tablas.

No hay nada que instalar ni que correr: solo se lee. El módulo está en https://github.com/OCA/field-service (la OCA, *Odoo Community Association*, mantiene módulos libres para Odoo). Entra a la carpeta `fieldservice/models` de la rama `17.0`: https://github.com/OCA/field-service/tree/17.0/fieldservice/models. Cada archivo define un modelo con `_name` y sus campos (`fields.Char`, `fields.Many2one`, etc.). Lee estos cuatro y llena la tabla:

| Archivo de la OCA | Modelo | Lo que se parece en `fsm-ejemplo` | Campos para mirar |
|---|---|---|---|
| `fsm_order.py` | `fsm.order` | `ordenes` (y `eventos`) | `stage_id`, `priority`, `type`, `location_id`, `person_id`, `request_early`, `request_late`, `scheduled_date_start`, `scheduled_duration`, `date_start`, `date_end`, `resolution`, `equipment_ids` |
| `fsm_location.py` | `fsm.location` | `casas` | `fsm_parent_id`, `territory_id`, `owner_id`, `contact_id` |
| `fsm_person.py` | `fsm.person` | `tecnicos` | `category_ids`, `territory_ids`, `calendar_id`, `team_id` |
| `fsm_stage.py` | `fsm.stage` | `ESTADOS` de `api/maquina.py` | `sequence`, `is_closed`, `stage_type` |

**Qué observar:** qué parte de tu modelo trae ya resuelta (la ubicación con jerarquía, el trabajador con su calendario y sus territorios, la ventana pedida por el cliente contra la agendada y la real, los equipos) y qué tendrías que agregar. Preguntas para guiarte: ¿las etapas (`fsm.stage`) son una lista fija en el código, como `ESTADOS`, o son datos que se cargan? ¿Hay algo parecido a `TRANSICIONES` que impida saltar de una etapa a cualquier otra? ¿Dónde quedaría la historia de cambios (pista: el modelo hereda `mail.thread`) y en qué se diferencia de la tabla `eventos`? ¿Hay algo como la bandeja de salida para avisarle al CRM? ¿Dónde pondrías el código de cierre, el código de causa y los seriales instalado y retirado?

## Capítulo 18: la app sin conexión y las pruebas

**Práctica:** con Python, simula la sincronización de tres teléfonos contra la API del capítulo anterior con cortes de red al azar y verifica que ninguna orden se pierda ni se duplique.

Tres teléfonos (Jorge, Marta y Hugo) bajan sus órdenes, trabajan sin señal guardando cada paso en una cola local con una clave única y sincronizan cuando hay señal. La red falla de dos maneras: el pedido no sale del teléfono (30 %) o el servidor lo recibe y la respuesta se pierde (15 %), el caso peligroso. Con la API levantada (`python -m uvicorn api.app:app --port 8000` en otra terminal):

```
python -m cap18.sincronizar
python -m cap18.sincronizar --regla sin-orden
python -m cap18.sincronizar --regla sin-orden --conflicto
```

Si no quieres levantar la API, agrega `--sin-servidor`: el script la corre adentro, con una base temporal. Las pruebas del simulador: `python -m pytest cap18 -v`.

**Qué observar:**

- Con la regla **`en-orden`** (cada teléfono manda su cola de a uno y se detiene en el primer corte), de 212 envíos 65 no salen y en 21 se pierde la respuesta. Los reenvíos usan la misma clave, así que el servidor reconoce 6 como repetidos y no duplica nada. Ningún cambio llega fuera de orden. Al final: 15 órdenes, 15 completadas, ninguna duplicada ni con eventos repetidos.
- Con **`sin-orden`** (todo lo pendiente a la vez, como varias subidas en paralelo), 11 cambios llegan antes que el paso anterior (por ejemplo, «en sitio» antes que «en camino»): la API los rechaza con 409 y quedan en la cola hasta que llega el anterior. El resultado final es el mismo, con más envíos.
- Con **`--conflicto`**, el despacho reasigna a Marta una orden que Jorge ya empezó sin señal. Cuando Jorge sincroniza, la API rechaza sus cambios (409, `orden_reasignada`) y el teléfono los descarta y avisa: la regla de este FSM es que gana el servidor. Piensa qué pasaría con la regla contraria.

## Pruebas

```
python -m pytest -q
```

Son 31 pruebas: las reglas de garantía (capítulo 12), la API (capítulo 17) y el simulador con varias semillas y las dos reglas (capítulo 18). Cada prueba de la API usa una base temporal: no toca tu `fsm.db`.
