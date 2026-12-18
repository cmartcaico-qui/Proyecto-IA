# Registro de diagnósticos — ProjectPulse

## 1. Identificación

- Proyecto: ProjectPulse.
- Responsable: Cecilia Martínez Caico.
- Bloque: 39 — Integración y pruebas parciales.
- Fecha: 18 de diciembre de 2026.
- Etapa: preparación Gate 3.
- Commit de referencia: 9abc852.

## 2. Objetivo

Registrar los hallazgos técnicos identificados
durante el desarrollo de las pruebas parciales
y los defectos funcionales introducidos de
manera controlada para evaluar su capacidad
de detección.

## 3. Metodología de diagnóstico

Cada diagnóstico se estructura considerando:

- Síntoma: comportamiento incorrecto observado.
- Localización: componente, archivo o función.
- Causa: origen técnico del comportamiento.
- Corrección: acción que recupera el comportamiento esperado.
- Prevención: mecanismos para evitar futuras regresiones.
- Evidencia: resultados de las comprobaciones realizadas.

Se distinguen dos tipos de diagnósticos:

- Hallazgos reales identificados durante el desarrollo.
- Defectos funcionales introducidos deliberadamente
  mediante pruebas de mutación.

Los defectos introducidos mediante mutaciones
no corresponden a errores pendientes del código
original de ProjectPulse.

## 4. Hallazgos reales del desarrollo

### H01 — Inicialización anticipada del servicio RAG

**Síntoma**

La importación del servicio RAG inicializaba
componentes externos, dificultando la ejecución
aislada de sus funciones internas.

**Localización**

Archivo: src/servicio_rag.py.

**Causa**

La creación del vectorstore, retriever, modelo
y cadena se realizaba durante la importación
del módulo.

**Corrección**

- Incorporación de obtener_componentes_rag().
- Inicialización diferida de componentes.
- Uso de lru_cache.
- Separación de procesar_consulta().
- Inyección del retriever y la cadena.

**Prevención**

- Mantener la separación entre inicialización
  y procesamiento.
- Utilizar dependencias simuladas en las pruebas.
- Incorporar pruebas de regresión ante futuras
  modificaciones del servicio.

**Evidencia**

- Importación sin inicialización inmediata del RAG.
- 15 pruebas parciales de procesamiento superadas.
- 44 pruebas de regresión existentes superadas.

**Estado:** corregido en el alcance de las pruebas
parciales. Pendiente validación integrada con
los servicios reales.

### H02 — Carga anticipada de variables de entorno

**Síntoma**

La importación del módulo de indexación cargaba
variables de entorno, incluso cuando solamente
se requerían funciones de procesamiento local.

**Localización**

Archivo: src/rag_indexer.py.

**Causa**

La ejecución de load_dotenv() se encontraba
en el nivel global del módulo.

**Corrección**

Traslado de load_dotenv() a las funciones
indexar_corpus() y cargar_vectorstore().

**Prevención**

- Evitar la carga de credenciales durante
  la importación de módulos de procesamiento.
- Mantener las pruebas de formateo e integridad
  independientes de servicios externos.

**Evidencia**

- 10 pruebas de formateo superadas.
- 14 pruebas de indexación superadas.
- 132 pruebas parciales superadas con
  credenciales ficticias.
- 132 pruebas parciales superadas sin las
  variables GEMINI_API_KEY y GOOGLE_API_KEY.

**Estado:** corregido.

### H03 — Configuración anticipada de trazabilidad

**Síntoma**

La importación de logs_rag.py configuraba
manejadores asociados al archivo real de logs.

Esto generaba efectos secundarios innecesarios
durante la importación de otros componentes,
incluido el registro de prompts.

**Localización**

Archivo: src/logs_rag.py.

Componentes relacionados:

- src/registro_prompts.py.
- src/servicio_rag.py.

**Causa**

La configuración de los manejadores de logging
se ejecutaba durante la importación del módulo.

**Corrección**

- Incorporación de configurar_logger().
- Configuración diferida de los manejadores.
- Inicialización explícita cuando se requiere
  ejecutar el servicio.

**Prevención**

- Evitar operaciones de escritura durante
  la importación de módulos.
- Simular el logger en pruebas parciales.
- Comprobar la trazabilidad en las pruebas
  de integración.

**Evidencia**

- 13 pruebas de gobernanza superadas.
- 15 pruebas de procesamiento RAG superadas.
- 132 pruebas parciales superadas.

**Estado:** corregido en el alcance del aislamiento.
Pendiente validación de la trazabilidad real
en el entorno integrado.

## 5. Diagnósticos de las mutaciones planificadas

Los siguientes defectos fueron introducidos
deliberadamente en copias temporales del proyecto.

### MUT01 — Omisión de fragmentos del contexto

**Síntoma**

El contexto generado contiene solamente el
primer fragmento recuperado, omitiendo los demás.

**Localización**

- Archivo: src/rag_indexer.py.
- Función: formatear_contexto().

**Causa**

Se restringe la iteración mediante:

    enumerate(chunks_recuperados[:1], start=1)

**Corrección**

Conservar la iteración sobre todos los fragmentos:

    enumerate(chunks_recuperados, start=1)

**Prevención**

Mantener pruebas que verifiquen la incorporación
de múltiples documentos, su orden, separación
y fragmentos pertenecientes a una misma fuente.

**Evidencia**

- test_formatear_varios_documentos.
- test_conservar_orden_documentos.
- test_fragmentos_misma_fuente.
- test_separacion_fragmentos.
- Resultado mutado: 4 failed, 6 passed.
- Regresión original: 10 passed.

**Estado:** defecto detectado y código conservado.

### MUT02 — Omisión de referencias inválidas

**Síntoma**

La función no identifica correctamente las
referencias inexistentes en el diccionario de citas.

**Localización**

- Archivo: src/servicio_rag.py.
- Función: validar_citas().

**Causa**

La condición que comprueba la existencia de
una referencia se reemplaza por:

    if False:

**Corrección**

Conservar la condición:

    if numero not in citas:

**Prevención**

Mantener pruebas con referencias inexistentes,
referencias válidas e inválidas simultáneamente
y diccionarios de citas vacíos.

**Evidencia**

- test_referencia_inexistente.
- test_citas_validas_e_invalidas.
- test_diccionario_citas_vacio.
- Resultado mutado: 3 failed, 9 passed.
- Regresión original: 12 passed.

**Estado:** defecto detectado y código conservado.

### MUT03 — Admisión de documentos sospechosos

**Síntoma**

Los documentos con patrones sospechosos son
incorporados al conjunto de documentos seguros.

**Localización**

Archivo: src/prevencion_prompt_inyeccion.py.

**Causa**

Se desactiva la condición que permite separar
los documentos sospechosos:

    if False:

**Corrección**

Conservar la condición original:

    if patrones:

**Prevención**

Mantener pruebas con documentos seguros,
sospechosos y conjuntos mixtos, verificando
su clasificación antes de construir el contexto.

**Evidencia**

- test_filtrar_documentos_mixtos.
- test_todos_documentos_sospechosos.
- Resultado mutado: 2 failed, 9 passed.
- Regresión original: 11 passed.

**Estado:** defecto detectado y código conservado.

### MUT04 — Eliminación de una restricción de entrada

**Síntoma**

El modelo Consulta acepta preguntas que superan
los 500 caracteres permitidos.

**Localización**

- Archivo: servicio/esquemas.py.
- Modelo: Consulta.

**Causa**

Se elimina la restricción de longitud máxima:

    max_length=None

**Corrección**

Conservar la restricción original:

    max_length=500

**Prevención**

Mantener pruebas de contrato y validación
de entradas en los límites permitidos,
incluyendo preguntas de 501 caracteres.

**Evidencia**

- test_consulta_invalida[pregunta3].
- Error observado: DID NOT RAISE ValidationError.
- Resultado mutado: 1 failed, 20 passed.
- Regresión original: 21 passed.

**Estado:** defecto detectado y código conservado.

### MUT05 — Omisión de la renumeración de citas

**Síntoma**

Las referencias presentes en la respuesta
no se adaptan correctamente al listado de
fuentes entregado por la API.

**Localización**

- Archivo: servicio/logica.py.
- Función: responder().

**Causa**

Se desactiva la condición que comprueba
la existencia de una equivalencia para
la referencia original.

**Corrección**

Conservar la condición:

    if int(cita.group(1)) in equivalencias

**Prevención**

Mantener pruebas de renumeración, citas
repetidas, orden de fuentes, referencias
de dos dígitos y referencias desconocidas.

**Evidencia**

- test_renumerar_citas.
- test_citas_repetidas.
- test_conservar_orden_fuentes.
- test_citas_dos_digitos.
- test_referencia_desconocida.
- Resultado mutado: 5 failed, 5 passed.
- Regresión original: 10 passed.

**Estado:** defecto detectado y código conservado.

### MUT06 — Aceptación de respuestas con citas inválidas

**Síntoma**

El servicio acepta una respuesta que contiene
una referencia válida y otra inexistente.

**Localización**

- Archivo: src/servicio_rag.py.
- Función: procesar_consulta().

**Causa**

Se elimina la comprobación de referencias
inválidas en la condición de rechazo:

    if not fuentes_validas:

**Corrección**

Conservar ambas condiciones:

    if referencias_invalidas or not fuentes_validas:

**Prevención**

Mantener pruebas que comprueben el rechazo
de respuestas con referencias inválidas,
aunque contengan otras referencias válidas.

**Evidencia**

- test_rechazar_citas_validas_e_invalidas.
- La respuesta mutada conservó las referencias
  [1] y [9], aunque solamente [1] era válida.
- Resultado mutado: 1 failed, 14 passed.
- Regresión original: 15 passed.

**Estado:** defecto detectado y código conservado.

### MUT07 — Exclusión del séptimo día de alerta

**Síntoma**

Un compromiso pendiente que vence exactamente
en siete días se clasifica como en_plazo
en lugar de por_vencer.

**Localización**

- Archivo: servicio/compromisos.py.
- Función: clasificar_vencimiento().

**Causa**

Se reemplaza el operador inclusivo por
un operador estrictamente menor:

    if dias_restantes < DIAS_ALERTA:

**Corrección**

Conservar la comparación inclusiva:

    if dias_restantes <= DIAS_ALERTA:

**Prevención**

Mantener pruebas de los límites temporales
y verificar la propagación de las alertas
al listado y a la consulta individual.

**Evidencia**

- test_clasificar_vencimiento.
- test_listar_compromisos.
- test_obtener_compromiso_existente.
- Resultado mutado: 3 failed, 23 passed.
- Regresión original: 26 passed.

**Estado:** defecto detectado y código conservado.

### MUT08 — Selección de prompts no aprobados

**Síntoma**

Una versión pendiente o rechazada puede
ser seleccionada como si estuviera aprobada.

También puede desplazar a una versión
previamente aprobada.

**Localización**

- Archivo: src/registro_prompts.py.
- Función: ultima_aprobada().

**Causa**

Se reemplaza la condición de aprobación por:

    and True

**Corrección**

Conservar el filtro de aprobación humana:

    and v.get("estado") == "aprobado"

**Prevención**

Mantener pruebas que verifiquen la exclusión
de versiones pendientes y rechazadas,
junto con la conservación de versiones
previamente aprobadas.

**Evidencia**

- test_contrato_version_aprobada.
- test_nueva_version_pendiente.
- test_rechazar_version.
- test_pendiente_no_reemplaza_aprobada.
- test_rechazada_no_reemplaza_aprobada.
- Resultado mutado: 5 failed, 8 passed.
- Regresión original: 13 passed.

**Estado:** defecto detectado y código conservado.

### MUT09 — Omisión de la validación de fragmentos vacíos

**Síntoma**

La función informa una integridad satisfactoria
aunque existan fragmentos vacíos o compuestos
únicamente por espacios en blanco.

**Localización**

- Archivo: src/rag_indexer.py.
- Función: verificar_integridad().

**Causa**

Se desactiva la condición que genera
la excepción ante fragmentos vacíos:

    if False:

**Corrección**

Conservar la condición:

    if vacios:

**Prevención**

Mantener pruebas parametrizadas con cadenas
vacías, espacios, saltos de línea y tabulaciones.

**Evidencia**

- test_rechazar_fragmentos_vacios.
- Dos casos parametrizados detectaron el defecto.
- Error observado: DID NOT RAISE ValueError.
- Resultado mutado: 2 failed, 12 passed.
- Regresión original: 14 passed.

**Estado:** defecto detectado y código conservado.

**Limitación específica**

La prueba verifica la función de integridad
de manera independiente. Su llamada dentro
de indexar_corpus() permanece comentada,
por lo que no se acredita todavía su aplicación
automática durante la indexación efectiva.

## 6. Diagnóstico de la mutación adicional

### MUT10 — Modificación involuntaria de datos originales

**Síntoma**

Los diccionarios originales de los compromisos
adquieren el atributo alerta después de ejecutar
listar_compromisos().

**Localización**

- Archivo: servicio/compromisos.py.
- Función: listar_compromisos().
- Línea: 67.

**Causa**

Se reemplaza la creación de una copia del
diccionario por una asignación directa:

    registro = compromiso

Ambas variables hacen referencia al mismo
objeto en memoria.

Por lo tanto, cualquier modificación realizada
sobre registro afecta también al diccionario
original del compromiso.

**Corrección**

Conservar la creación de una copia superficial:

    registro = compromiso.copy()

Esto permite incorporar el atributo alerta
sin modificar las claves del diccionario original.

**Prevención**

- Mantener pruebas de conservación de los datos.
- Verificar que las funciones de consulta no
  introduzcan efectos secundarios innecesarios.
- Comprobar la independencia de los registros
  generados respecto de los datos de entrada.

**Evidencia**

Prueba que detectó el defecto:

    test_listar_sin_modificar_originales

Resultado mutado:

    1 failed, 25 passed in 1.01s

Resultado de la regresión:

    26 passed in 0.29s

Código de salida del verificador: 0.

Huella SHA-256 conservada:

    9b4b2bc5b70bb47e8067eee7a02f2592c32ac47331605ed08b152643ac84413e

**Estado:** defecto detectado y código conservado.

**Limitación específica**

El método copy() genera una copia superficial
del diccionario.

La protección comprobada corresponde a la
incorporación del atributo alerta en el nivel
principal del registro.

No garantiza la independencia de estructuras
anidadas que pudieran modificarse posteriormente.

En el alcance actual de listar_compromisos(),
la copia superficial resulta suficiente para
el comportamiento evaluado.

## 7. Consolidado de diagnósticos

### 7.1. Hallazgos reales del desarrollo

| ID | Hallazgo | Archivo | Estado |
|---|---|---|---|
| H01 | Inicialización anticipada del RAG | src/servicio_rag.py | Corregido en alcance parcial |
| H02 | Carga anticipada de credenciales | src/rag_indexer.py | Corregido |
| H03 | Configuración anticipada de trazabilidad | src/logs_rag.py | Corregido en alcance parcial |

Los hallazgos motivaron refactorizaciones
acotadas para mejorar el aislamiento y la
capacidad de prueba de los componentes.

### 7.2. Defectos funcionales controlados

| ID | Componente | Defecto introducido | Fallos | Estado |
|---|---|---|---:|---|
| MUT01 | Formateador | Omisión de fragmentos | 4 | Detectado |
| MUT02 | Citación | Omisión de referencias inválidas | 3 | Detectado |
| MUT03 | Seguridad | Admisión de documentos sospechosos | 2 | Detectado |
| MUT04 | Contratos | Eliminación de longitud máxima | 1 | Detectado |
| MUT05 | Adaptador | Omisión de renumeración | 5 | Detectado |
| MUT06 | Procesamiento RAG | Aceptación de citas inválidas | 1 | Detectado |
| MUT07 | Compromisos | Exclusión del séptimo día | 3 | Detectado |
| MUT08 | Gobernanza | Selección de prompts no aprobados | 5 | Detectado |
| MUT09 | Indexación | Admisión de fragmentos vacíos | 2 | Detectado |
| MUT10 | Compromisos | Modificación de datos originales | 1 | Detectado |
| Total | 9 componentes | 10 mutaciones | 27 | 10/10 |

### 7.3. Indicadores finales

- Hallazgos reales documentados: 3.
- Diagnósticos de mutaciones planificadas: 9.
- Diagnósticos de mutaciones adicionales: 1.
- Total de diagnósticos documentados: 13.
- Mutaciones detectadas: 10 de 10.
- Fallos funcionales provocados: 27.
- Errores técnicos durante las mutaciones: 0.
- Pruebas omitidas durante las mutaciones: 0.
- Comprobaciones de conservación: 10 de 10.
- Pruebas parciales superadas: 132 de 132.
- Pruebas de regresión existentes: 44 de 44.
- Criterios PAR cumplidos: 5 de 5.

### 7.4. Interpretación

Los tres hallazgos reales corresponden a
dificultades de aislamiento identificadas
durante la preparación de las pruebas.

Los diez defectos funcionales corresponden
a modificaciones deliberadas realizadas
sobre copias temporales del proyecto.

Los 27 fallos registrados demuestran la
capacidad de las pruebas para detectar
los defectos introducidos.

No corresponden a 27 errores pendientes
del código productivo.

Las pruebas de regresión y las huellas
SHA-256 confirman la conservación de los
archivos originales durante las mutaciones.

## 8. Limitaciones y acciones preventivas

### 8.1. Limitaciones del diagnóstico

Los diagnósticos realizados corresponden al
alcance de las pruebas parciales del Bloque 39.

Se identifican las siguientes limitaciones:

- Las pruebas utilizan dependencias simuladas
  y datos controlados.
- No se ha medido la cobertura de líneas de código.
- La detección del 100 % corresponde exclusivamente
  a las diez mutaciones ejecutadas.
- La inicialización diferida del RAG requiere
  validación integrada con Gemini y ChromaDB.
- La configuración diferida de trazabilidad
  requiere comprobación con los registros reales.
- La validación de integridad permanece sin
  activación dentro de indexar_corpus().
- La ejecución con el Wi-Fi desconectado fue
  confirmada, aunque no descarta otras interfaces
  o comunicaciones locales.
- La imagen Docker todavía no ha sido reconstruida
  con las refactorizaciones realizadas.

### 8.2. Acciones preventivas

| ID | Acción preventiva | Componente | Estado |
|---|---|---|---|
| AP01 | Ejecutar pruebas parciales ante cambios funcionales | General | Implementado |
| AP02 | Mantener pruebas de contratos y casos límite | Contratos | Implementado |
| AP03 | Comprobar referencias y fuentes documentales | RAG | Implementado |
| AP04 | Evaluar documentos seguros y sospechosos | Seguridad | Implementado |
| AP05 | Verificar la aprobación humana de prompts | Gobernanza | Implementado |
| AP06 | Comprobar límites temporales de alertas | Compromisos | Implementado |
| AP07 | Proteger los datos originales ante consultas | Compromisos | Implementado |
| AP08 | Evaluar la activación de la validación de integridad | Indexación | Pendiente |
| AP09 | Validar la inicialización diferida con servicios reales | RAG | Pendiente |
| AP10 | Comprobar la trazabilidad en el entorno integrado | Trazabilidad | Pendiente |
| AP11 | Reconstruir y validar la imagen contenerizada | Docker | Pendiente |

### 8.3. Procedimiento ante futuras regresiones

Cuando una prueba falle durante el desarrollo
se deberá:

1. Identificar el síntoma observado.
2. Localizar el componente afectado.
3. Analizar la causa del comportamiento.
4. Aplicar una corrección acotada.
5. Ejecutar nuevamente la prueba afectada.
6. Ejecutar las pruebas de regresión relacionadas.
7. Documentar el diagnóstico y su evidencia.
8. Incorporar medidas preventivas cuando corresponda.

Se deberá evitar modificar las pruebas solamente
para obtener resultados satisfactorios sin
resolver la causa del defecto.

### 8.4. Comandos de verificación

Pruebas parciales:

    python -m pytest tests/parciales/ -q

Regresión de la línea base:

    python -m pytest tests/test_api.py tests/test_api_projectpulse.py tests/test_compromisos.py -q

Verificación de criterios de aceptación:

    python verificar_parciales.py

Las pruebas deberán ejecutarse antes de incorporar
modificaciones que puedan afectar el comportamiento
funcional de ProjectPulse.

### 8.5. Conclusión

El registro de diagnósticos permite relacionar
los síntomas observados con sus causas técnicas,
correcciones y mecanismos de prevención.

Los resultados obtenidos respaldan la capacidad
de detección de defectos de las pruebas parciales
y la conservación del comportamiento evaluado.

Se documentaron tres hallazgos reales y diez
mutaciones funcionales controladas.

Las 176 pruebas de regresión fueron superadas
y el verificador confirmó el cumplimiento
de los cinco criterios PAR.

Las limitaciones identificadas deberán
considerarse durante las siguientes etapas
de integración y preparación del Gate 3.

Documento complementario:

    docs/pruebas_parciales.md
