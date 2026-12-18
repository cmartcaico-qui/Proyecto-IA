# Plan de pruebas parciales — ProjectPulse

## 1. Identificación

- Proyecto: ProjectPulse.
- Responsable: Cecilia Martínez Caico.
- Bloque: 39 — Integración y pruebas parciales.
- Fecha: 18 de diciembre de 2026.
- Etapa: preparación Gate 3.
- Commit de referencia: 9abc852.

## 2. Objetivo

Evaluar de manera aislada los componentes funcionales
de ProjectPulse, verificando sus contratos, comportamiento,
casos límite y capacidad de detección de defectos.

La estrategia busca fortalecer el MVP existente sin
modificar innecesariamente su arquitectura, sus reglas
de negocio ni sus contratos externos.

## 3. Línea base

Antes de realizar modificaciones se ejecutaron las
pruebas existentes mediante el comando:

    python -m pytest tests/test_api.py tests/test_api_projectpulse.py tests/test_compromisos.py -q

Resultado:

    44 passed in 11.26s

El repositorio se encontraba limpio y sincronizado
con origin/main.

## 4. Plan de pruebas parciales

| Componente | Entrada | Salida | Doble | Archivo | Defecto introducido | Detectado |
|---|---|---|---|---|---|---|
| Formateador | Lista de Document | Contexto str y diccionario de citas | Documentos fijos | tests/parciales/test_formateador.py | Omitir fragmentos del contexto | Sí |
| Citación | Respuesta str y diccionario de citas | Fuentes válidas y referencias inválidas | Respuestas y citas fijas | tests/parciales/test_citas.py | Ignorar referencias inválidas | Sí |
| Seguridad | Texto y lista de Document | Patrones detectados y documentos clasificados | Documentos seguros y sospechosos | tests/parciales/test_seguridad.py | Permitir documentos sospechosos | Sí |
| Contratos | Datos válidos e incompatibles | Modelo validado o ValidationError | Diccionarios controlados | tests/parciales/test_contratos.py | Eliminar una restricción de longitud | Sí |
| Adaptador | Pregunta y respuesta interna del RAG | Respuesta str y lista de fuentes | Servicio RAG simulado | tests/parciales/test_adaptador.py | Omitir la renumeración de citas | Sí |
| Procesamiento RAG | Pregunta str | Diccionario con respuesta y fuentes | Retriever y cadena simulados | tests/parciales/test_procesamiento_rag.py | Desactivar el rechazo de citas inválidas | Sí |
| Compromisos | Registros y fecha de referencia | Alertas y compromisos | Datos simulados y JSON temporal | tests/parciales/test_compromisos.py | Excluir el séptimo día del horizonte de alerta | Sí |
| Gobernanza | Texto del prompt y decisión humana | Versiones registradas y aprobadas | Registro JSON temporal | tests/parciales/test_gobernanza.py | Permitir activar versiones no aprobadas | Sí |
| Indexación | Documentos controlados | Identificadores y validación de integridad | Fragmentos fijos | tests/parciales/test_indexacion.py | Omitir la detección de fragmentos vacíos | Sí |

## 5. Estrategia de aislamiento

Las pruebas parciales deberán ejecutarse:

- Sin llamadas reales a Gemini.
- Sin consultar el índice persistido de ChromaDB.
- Sin requerir conexión a Internet.
- Sin requerir credenciales reales.
- Sin levantar la aplicación FastAPI.
- Sin utilizar TestClient.
- Sin depender de Docker.
- Sin modificar documentos ni registros operativos.
- Sin escribir en los archivos reales de trazabilidad.

Se utilizarán documentos controlados, MagicMock,
monkeypatch, tmp_path y otros dobles de prueba
cuando corresponda.

## 6. Criterios de aceptación

- PAR-1: plan completo con componentes y archivos.
- PAR-2: al menos tres pruebas por componente y una
  cuyo nombre comience por test_contrato.
- PAR-3: pruebas aisladas de dependencias externas.
- PAR-4: ejecución exitosa de las pruebas parciales.
- PAR-5: detección de los defectos planificados.

Adicionalmente:

- Ejecutar las pruebas con y sin credenciales simuladas.
- Ejecutar las pruebas sin conexión a Internet.
- Detectar al menos una mutación funcional adicional.
- Verificar la integridad del código original.
- Ejecutar las pruebas de regresión existentes.

## 7. Hallazgos previos

### H01 — Inicialización del servicio RAG

La importación de servicio_rag.py inicializa el
vectorstore, el retriever, el modelo y el registro
de prompts.

Se evaluará cómo aislar estas dependencias sin
alterar el comportamiento funcional del servicio.

### H02 — Dependencias del formateador

rag_indexer.py importa dependencias externas y
carga variables de entorno, aunque algunas de
sus funciones solamente realizan procesamiento local.

### H03 — Contratos internos y externos

ProjectPulse dispone de modelos Pydantic para
las entradas y salidas de la API.

Se evaluará la necesidad de contratos adicionales
en los límites entre componentes internos.

### H04 — Adaptador RAG y API

La renumeración de citas es una responsabilidad
específica de ProjectPulse que requiere pruebas
parciales independientes.

### H05 — Pruebas de compromisos

Las pruebas actuales combinan clasificación de
vencimientos, lectura de datos y validaciones HTTP.

Se incorporarán pruebas parciales con fechas y
datos controlados, conservando la cobertura existente.

### H06 — Fragmentación documental

El archivo test_chunking.py corresponde a un
ejercicio experimental sin aserciones automatizadas.

No se contabiliza como prueba parcial automatizada.

### H07 — Registro de prompts y trazabilidad

registro_prompts.py importa generar_huella desde
logs_rag.py, cuya inicialización configura un
archivo de logs real.

Se evaluará el desacoplamiento de esta dependencia.

### H08 — Componentes de Gates anteriores

Los módulos de cadena, orquestación y agente
constituyen antecedentes del desarrollo.

Sus pruebas se conservarán como cobertura
complementaria sin ampliar innecesariamente
el alcance del MVP actual.

## 8. Estrategia de conservación

Se conservarán:

- Los endpoints existentes de FastAPI.
- Los contratos externos de la API.
- Las reglas de vencimiento y alertas.
- El modelo Gemini configurado.
- El retriever y su configuración actual.
- El índice persistido de ChromaDB.
- Las versiones aprobadas de prompts.
- Los mecanismos de seguridad y trazabilidad.
- La configuración de Docker Compose.
- Las pruebas desarrolladas anteriormente.

Cualquier modificación deberá ser justificada
y comprobada mediante pruebas de regresión.

## 9. Estado inicial

- Componentes planificados: 9.
- Línea base de regresión: 44 pruebas superadas.
- Nuevas pruebas parciales: pendientes.
- Mutaciones funcionales: pendientes.
- Verificación PAR-1 a PAR-5: pendiente.
- Independencia de credenciales: pendiente.
- Independencia de Internet: pendiente.
- Adaptación de verificadores: pendiente.

## 10. Refactorizaciones realizadas

Para permitir la ejecución aislada de las pruebas
parciales se realizaron modificaciones acotadas
en tres archivos del proyecto.

### 10.1. src/servicio_rag.py

Situación inicial:

- La importación del módulo inicializaba el modelo,
  el vectorstore, el retriever y el registro de prompts.
- Las pruebas de funciones internas podían activar
  dependencias externas innecesariamente.

Modificaciones:

- Incorporación de obtener_componentes_rag().
- Inicialización diferida de los componentes RAG.
- Uso de lru_cache para reutilizar los componentes.
- Separación de procesar_consulta() y responder_consulta().
- Inyección del retriever y la cadena en procesar_consulta().

Resultado:

- Posibilidad de utilizar dobles de prueba.
- Conservación de la interfaz pública del servicio.
- Separación entre inicialización y procesamiento.
- Importación sin inicialización inmediata del RAG.

### 10.2. src/rag_indexer.py

Situación inicial:

- La carga de variables de entorno se realizaba
  durante la importación del módulo.

Modificaciones:

- Traslado de load_dotenv() a las funciones
  indexar_corpus() y cargar_vectorstore().

Resultado:

- Las funciones de procesamiento local pueden
  probarse sin cargar credenciales durante la importación.
- Se conserva la configuración de embeddings,
  fragmentación e indexación existente.

### 10.3. src/logs_rag.py

Situación inicial:

- La importación del módulo configuraba los
  manejadores de trazabilidad y el archivo real de logs.

Modificaciones:

- Incorporación de configurar_logger().
- Configuración diferida de los manejadores.
- Inicialización explícita cuando se requiere
  ejecutar el servicio.

Resultado:

- Las pruebas pueden importar los módulos sin
  configurar inmediatamente archivos reales de logs.
- Se conserva el mecanismo de trazabilidad existente.

### 10.4. Decisiones de alcance

Las refactorizaciones se limitaron a facilitar
el aislamiento y la capacidad de prueba del MVP.

No se modificaron intencionalmente:

- Los contratos externos de FastAPI.
- Las reglas de negocio de compromisos.
- El modelo Gemini seleccionado.
- La configuración del retriever.
- Los mecanismos de validación de citas.
- Los mecanismos de seguridad documental.
- El registro de versiones aprobadas de prompts.
- La configuración de Docker Compose.

La conservación funcional deberá comprobarse
mediante la regresión general del proyecto.

### 10.5. Limitaciones identificadas

- La inicialización diferida utiliza una caché
  por proceso.
- La primera consulta puede incluir el tiempo
  de inicialización de los componentes.
- Las pruebas parciales no sustituyen las
  pruebas de integración con servicios reales.
- La validación de integridad documental se
  prueba de forma independiente, pero su llamada
  dentro de indexar_corpus() permanece comentada.
- No se ha validado todavía la imagen Docker
  con las refactorizaciones de este bloque.

## 11. Resultados de pruebas parciales

### 11.1. Cobertura por componente

| Componente | Pruebas ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Formateador | 10 | 10 | 0 |
| Citación | 12 | 12 | 0 |
| Seguridad | 11 | 11 | 0 |
| Contratos | 21 | 21 | 0 |
| Adaptador | 10 | 10 | 0 |
| Procesamiento RAG | 15 | 15 | 0 |
| Compromisos | 26 | 26 | 0 |
| Gobernanza | 13 | 13 | 0 |
| Indexación | 14 | 14 | 0 |
| **Total** | **132** | **132** | **0** |

### 11.2. Ejecución conjunta

Comando utilizado:

    python -m pytest tests/parciales/ -q

Resultado de referencia:

    132 passed in 5.73s

Indicadores:

- Componentes evaluados: 9 de 9.
- Pruebas ejecutadas: 132.
- Pruebas superadas: 132.
- Pruebas fallidas: 0.
- Tasa de aprobación: 100 %.

### 11.3. Alcance de las pruebas

Las pruebas parciales evalúan:

- Contratos de entrada y salida.
- Tipos y estructuras de datos.
- Comportamiento funcional esperado.
- Casos válidos e inválidos.
- Casos límite.
- Entradas y resultados vacíos.
- Manejo de excepciones.
- Conservación de datos originales.
- Validación de citas y fuentes.
- Seguridad documental.
- Gobernanza y aprobación humana.
- Clasificación de alertas de vencimiento.
- Integridad de fragmentos documentales.
- Trazabilidad mediante dependencias simuladas.

### 11.4. Organización de las pruebas

Las pruebas se encuentran en tests/parciales/.

Cada componente dispone de un archivo de pruebas
independiente y al menos una prueba de contrato.

El archivo conftest.py permite resolver las rutas
de importación desde la raíz del proyecto.

No se requiere configurar PYTHONPATH manualmente
para ejecutar el conjunto de pruebas parciales.

### 11.5. Interpretación de los resultados

La aprobación del 100 % de las pruebas demuestra
el cumplimiento de los comportamientos evaluados
bajo condiciones controladas.

Este resultado no equivale a una cobertura del
100 % de las líneas de código ni garantiza la
ausencia de defectos no contemplados.

Las pruebas parciales complementan las pruebas
de integración, regresión y extremo a extremo.

## 12. Evidencias de las mutaciones planificadas

### 12.1. Metodología

Para comprobar la capacidad de detección de defectos
se utilizó verificar_defectos.py, adaptado a la
estructura de ProjectPulse.

El procedimiento consistió en:

1. Identificar la instrucción original.
2. Registrar la huella SHA-256 del archivo.
3. Crear una copia temporal de los archivos autorizados.
4. Introducir un defecto funcional controlado.
5. Ejecutar las pruebas parciales correspondientes.
6. Verificar los fallos mediante el informe JUnit XML.
7. Eliminar la copia temporal.
8. Comparar la huella SHA-256 del archivo original.
9. Ejecutar nuevamente las pruebas sin la mutación.

Una mutación se considera detectada cuando existe
al menos un fallo de prueba y no se presentan
errores técnicos durante su ejecución.

### 12.2. Defectos introducidos

#### MUT01 — Formateador

Archivo: src/rag_indexer.py.

Original:

    enumerate(chunks_recuperados, start=1)

Mutación:

    enumerate(chunks_recuperados[:1], start=1)

Defecto: omitir los fragmentos posteriores al primero.

Resultado: 4 failed, 6 passed.

#### MUT02 — Citación

Archivo: src/servicio_rag.py.

Original:

    if numero not in citas:

Mutación:

    if False:

Defecto: omitir la identificación de referencias
inexistentes.

Resultado: 3 failed, 9 passed.

#### MUT03 — Seguridad documental

Archivo: src/prevencion_prompt_inyeccion.py.

Original:

    if patrones:

Mutación:

    if False:

Defecto: permitir que documentos sospechosos
sean incorporados al contexto seguro.

Resultado: 2 failed, 9 passed.

#### MUT04 — Contratos

Archivo: servicio/esquemas.py.

Original:

    max_length=500

Mutación:

    max_length=None

Defecto: eliminar la longitud máxima permitida
para las preguntas.

Resultado: 1 failed, 20 passed.

#### MUT05 — Adaptador

Archivo: servicio/logica.py.

Original:

    if int(cita.group(1)) in equivalencias

Mutación:

    if False

Defecto: omitir la renumeración de las citas
en la respuesta entregada por la API.

Resultado: 5 failed, 5 passed.

#### MUT06 — Procesamiento RAG

Archivo: src/servicio_rag.py.

Original:

    if referencias_invalidas or not fuentes_validas:

Mutación:

    if not fuentes_validas:

Defecto: aceptar respuestas que contienen
referencias válidas e inválidas simultáneamente.

Resultado: 1 failed, 14 passed.

#### MUT07 — Compromisos

Archivo: servicio/compromisos.py.

Original:

    if dias_restantes <= DIAS_ALERTA:

Mutación:

    if dias_restantes < DIAS_ALERTA:

Defecto: excluir el séptimo día del horizonte
de alertas preventivas.

Resultado: 3 failed, 23 passed.

#### MUT08 — Gobernanza

Archivo: src/registro_prompts.py.

Original:

    and v.get("estado") == "aprobado"

Mutación:

    and True

Defecto: permitir la selección de versiones
pendientes o rechazadas de un prompt.

Resultado: 5 failed, 8 passed.

#### MUT09 — Indexación

Archivo: src/rag_indexer.py.

Original:

    if vacios:

Mutación:

    if False:

Defecto: omitir el rechazo de fragmentos vacíos
o compuestos únicamente por espacios en blanco.

Resultado: 2 failed, 12 passed.

### 12.3. Consolidado de resultados

| Mutación | Componente | Fallidas | Superadas | Detectada |
|---|---|---:|---:|---|
| MUT01 | Formateador | 4 | 6 | Sí |
| MUT02 | Citación | 3 | 9 | Sí |
| MUT03 | Seguridad | 2 | 9 | Sí |
| MUT04 | Contratos | 1 | 20 | Sí |
| MUT05 | Adaptador | 5 | 5 | Sí |
| MUT06 | Procesamiento RAG | 1 | 14 | Sí |
| MUT07 | Compromisos | 3 | 23 | Sí |
| MUT08 | Gobernanza | 5 | 8 | Sí |
| MUT09 | Indexación | 2 | 12 | Sí |
| **Total** | **9 componentes** | **26** | **106** | **9/9** |

### 12.4. Indicadores de detección

- Mutaciones planificadas: 9.
- Mutaciones ejecutadas: 9.
- Mutaciones detectadas: 9.
- Tasa de detección: 100 %.
- Fallos funcionales provocados: 26.
- Errores técnicos: 0.
- Pruebas omitidas: 0.
- Códigos de salida del verificador: 0 en los nueve casos.
- Conservación del código original: 9 de 9 comprobaciones.

### 12.5. Interpretación

Las pruebas parciales detectaron todos los defectos
funcionales introducidos deliberadamente.

Los fallos registrados corresponden a las mutaciones
controladas y no a defectos pendientes del código
original.

Después de cada mutación se verificó la conservación
del archivo original y se ejecutaron satisfactoriamente
las pruebas correspondientes.

La tasa de detección del 100 % se refiere exclusivamente
a las nueve mutaciones planificadas. No representa
una garantía de detección de todos los defectos posibles.

## 13. Mutación funcional adicional

### 13.1. Identificación

- Identificador: MUT10.
- Componente: Compromisos.
- Archivo: servicio/compromisos.py.
- Función: listar_compromisos().
- Línea: 67.
- Archivo de pruebas: tests/parciales/test_compromisos.py.

### 13.2. Defecto introducido

Código original:

    registro = compromiso.copy()

Código mutado:

    registro = compromiso

La mutación elimina la creación de una copia
independiente del diccionario original.

Como consecuencia, la incorporación del atributo
alerta modifica también los datos originales
del compromiso en memoria.

### 13.3. Evidencia de detección

Prueba que detectó el defecto:

    test_listar_sin_modificar_originales

Resultado de la ejecución:

    1 failed, 25 passed in 1.01s

    Pruebas registradas: 26
    Fallos: 1
    Errores: 0
    Omitidas: 0
    DETECTADO: Las pruebas fallaron con la mutación

Código de salida del verificador: 0.

La prueba detectó que los diccionarios originales
contenían el atributo alerta después de ejecutar
listar_compromisos().

### 13.4. Conservación del código original

Huella SHA-256 antes y después de la mutación:

    9b4b2bc5b70bb47e8067eee7a02f2592c32ac47331605ed08b152643ac84413e

Resultado de la regresión del componente:

    26 passed in 0.29s

Se confirmó que el archivo original permaneció
intacto y que las pruebas recuperaron su resultado
satisfactorio después de eliminar la copia temporal.

### 13.5. Consolidado general de mutaciones

| Indicador | Resultado |
|---|---:|
| Mutaciones planificadas detectadas | 9/9 |
| Mutaciones adicionales detectadas | 1/1 |
| Total de mutaciones detectadas | 10/10 |
| Tasa de detección | 100 % |
| Ejecuciones de pruebas sobre código mutado | 158 |
| Fallos funcionales provocados | 27 |
| Pruebas superadas sobre código mutado | 131 |
| Errores técnicos | 0 |
| Pruebas omitidas | 0 |
| Comprobaciones de conservación satisfactorias | 10/10 |

### 13.6. Interpretación

La mutación adicional permite comprobar que
las pruebas no solamente verifican los resultados
funcionales, sino también la conservación de
los datos originales en memoria.

El conjunto de diez mutaciones fortalece la
confianza en las pruebas parciales desarrolladas.

La cantidad de 158 ejecuciones incluye las
26 pruebas del componente Compromisos ejecutadas
nuevamente durante la mutación adicional.

No corresponde a 158 pruebas independientes:
el conjunto original continúa siendo de 132 pruebas.

## 14. Independencia de credenciales y conexión

### 14.1. Ejecución con credenciales ficticias

Comando utilizado:

    GEMINI_API_KEY=clave_ficticia GOOGLE_API_KEY=clave_ficticia python -m pytest tests/parciales/ -q

Resultado:

    132 passed in 6.33s

Las pruebas superaron la ejecución utilizando
valores ficticios en las variables de entorno
asociadas a las credenciales de Gemini.

No fue necesario modificar el archivo .env.

### 14.2. Ejecución sin variables de credenciales

Comando utilizado:

    env -u GEMINI_API_KEY -u GOOGLE_API_KEY python -m pytest tests/parciales/ -q

Resultado:

    132 passed in 5.03s

Las pruebas se ejecutaron satisfactoriamente
sin las variables de entorno GEMINI_API_KEY
y GOOGLE_API_KEY heredadas por el proceso.

### 14.3. Comprobación de independencia de Internet

Comando utilizado:

    env -u GEMINI_API_KEY -u GOOGLE_API_KEY python -m pytest tests/parciales/ -q

Resultado:

    132 passed in 4.35s

La ejecución fue satisfactoria.

La responsable confirmó que esta ejecución
se realizó con el Wi-Fi desconectado.

### 14.4. Consolidado de resultados

| Condición | Ejecutadas | Superadas | Tiempo | Estado |
|---|---:|---:|---:|---|
| Credenciales ficticias | 132 | 132 | 6.33 s | Verificado |
| Sin variables de credenciales | 132 | 132 | 5.03 s | Verificado |
| Wi-Fi desconectado | 132 | 132 | 4.35 s | Verificado |

### 14.5. Mecanismos de aislamiento

El aislamiento de las pruebas se fundamenta en:

- Utilización de documentos controlados.
- Uso de MagicMock y monkeypatch.
- Inyección de dependencias simuladas.
- Inicialización diferida de componentes RAG.
- Utilización de archivos JSON temporales.
- Configuración diferida de la trazabilidad.
- Separación entre procesamiento y servicios externos.

### 14.6. Limitaciones de la comprobación

La eliminación temporal de las variables de
entorno no implica la eliminación del archivo
.env ni de otras posibles fuentes de credenciales.

Las pruebas parciales no reemplazan las pruebas
de integración con Gemini y ChromaDB reales.

La ejecución con el Wi-Fi desconectado fue
confirmada por la responsable. Esto no descarta
otras posibles interfaces o comunicaciones locales.

Los resultados corresponden exclusivamente
al conjunto de pruebas parciales desarrollado
durante el Bloque 39.

## 15. Conservación del código original

### 15.1. Mecanismo de comprobación

Antes y después de cada mutación se calculó
la huella SHA-256 del archivo productivo mediante
el comando sha256sum.

La coincidencia de las huellas permitió comprobar
que las mutaciones no alteraron los archivos
originales del proyecto.

### 15.2. Huellas SHA-256 verificadas

#### src/rag_indexer.py

Mutaciones: MUT01 y MUT09.

    01c86c23cd8d4fe4fad0a36544a87e68ba8c5d433ce9edb149b6be292ee091df

#### src/servicio_rag.py

Mutaciones: MUT02 y MUT06.

    16307fb79f86eda344f742425276015334030ccdeada01a574a1735c1610ef86

#### src/prevencion_prompt_inyeccion.py

Mutación: MUT03.

    b7411d99a9847b122c1c38e0a146472236a2dc4167a5e380669e140f3c380148

#### servicio/esquemas.py

Mutación: MUT04.

    af20115b5e4c2e91e44dd865d6f8dc688957c5518d2cb3f8040fea6f78927418

#### servicio/logica.py

Mutación: MUT05.

    310d1441a546329b1bd2bc14e36a77ba70101a436a2d247c7feb12c8a109cd0e

#### servicio/compromisos.py

Mutaciones: MUT07 y MUT10.

    9b4b2bc5b70bb47e8067eee7a02f2592c32ac47331605ed08b152643ac84413e

#### src/registro_prompts.py

Mutación: MUT08.

    1831d30c6850846a57ef7b3d17ada12e2f8a36978431bc173829dc29e2240973

### 15.3. Regresión posterior a cada mutación

| Mutación | Componente | Pruebas superadas | Huella conservada |
|---|---|---:|---|
| MUT01 | Formateador | 10 | Sí |
| MUT02 | Citación | 12 | Sí |
| MUT03 | Seguridad | 11 | Sí |
| MUT04 | Contratos | 21 | Sí |
| MUT05 | Adaptador | 10 | Sí |
| MUT06 | Procesamiento RAG | 15 | Sí |
| MUT07 | Compromisos | 26 | Sí |
| MUT08 | Gobernanza | 13 | Sí |
| MUT09 | Indexación | 14 | Sí |
| MUT10 | Compromisos | 26 | Sí |
| **Total** | **10 mutaciones** | **158** | **10/10** |

### 15.4. Protección del entorno productivo

El verificador de defectos utiliza una lista
de archivos autorizados para construir una
copia temporal del proyecto.

Se excluyen de dicha copia:

- Archivos de credenciales.
- Entorno virtual.
- Repositorio Git.
- Corpus documental real.
- Índice persistido de ChromaDB.
- Registros operativos de compromisos.
- Registro real de versiones de prompts.
- Archivos reales de trazabilidad.

Las mutaciones se ejecutan sobre la copia temporal,
que se elimina al finalizar el procedimiento.

### 15.5. Resultado de conservación

- Archivos productivos sometidos a mutaciones: 7.
- Mutaciones ejecutadas: 10.
- Comparaciones de huellas satisfactorias: 10.
- Ejecuciones de regresión posteriores: 10.
- Casos de prueba superados en dichas regresiones: 158.
- Alteraciones del código original por mutaciones: 0.

Las huellas corresponden al código existente
después de las refactorizaciones del Bloque 39
y antes de introducir cada mutación.

Por lo tanto, esta comprobación demuestra
la conservación de los archivos durante las
mutaciones, pero no implica que sean idénticos
a los archivos del commit inicial 9abc852.

## 16. Regresión y verificación final

### 16.1. Regresión de la línea base

Comando utilizado:

    python -m pytest tests/test_api.py tests/test_api_projectpulse.py tests/test_compromisos.py -q

Resultado inicial:

    44 passed in 11.26s

Resultado posterior a las refactorizaciones:

    44 passed in 10.68s

Las 44 pruebas existentes fueron superadas
antes y después de las modificaciones
realizadas durante el Bloque 39.

### 16.2. Regresión de las pruebas parciales

Comando utilizado:

    python -m pytest tests/parciales/ -q

Resultado final:

    132 passed in 4.96s

Las pruebas parciales fueron superadas
después de completar las diez mutaciones
y comprobar la conservación del código.

### 16.3. Consolidado de regresión

| Conjunto | Ejecutadas | Superadas | Fallidas | Tiempo |
|---|---:|---:|---:|---:|
| Línea base | 44 | 44 | 0 | 10.68 s |
| Pruebas parciales | 132 | 132 | 0 | 4.96 s |
| Total | 176 | 176 | 0 | 15.64 s |

Los tiempos corresponden a dos ejecuciones
independientes.

No se considera la diferencia de tiempos
respecto de la línea base como evidencia
suficiente de una mejora de rendimiento.

### 16.4. Verificación de criterios PAR

Comando utilizado:

    python verificar_parciales.py

Salida obtenida:

    PASA  PAR-1 plan con sus componentes y archivos -> 9 componentes con sus archivos
    PASA  PAR-2 3+ pruebas y una de contrato -> 9 archivos con 3+ pruebas y contrato
    PASA  PAR-3 pruebas aisladas -> sin patrones prohibidos de red, Docker o entorno real
    PASA  PAR-4 las pruebas pasan -> pasan 132 pruebas
    PASA  PAR-5 cada defecto fue detectado -> 9 defectos detectados

    5 de 5 comprobaciones cumplidas

### 16.5. Consolidado de criterios de aceptación

| Criterio | Evidencia | Resultado |
|---|---|---|
| PAR-1 | Nueve componentes planificados | PASA |
| PAR-2 | Nueve archivos con pruebas y contratos | PASA |
| PAR-3 | Ausencia de patrones prohibidos | PASA |
| PAR-4 | 132 pruebas parciales superadas | PASA |
| PAR-5 | Nueve defectos planificados detectados | PASA |

Cumplimiento del verificador: 5 de 5 criterios.

### 16.6. Alcance de la verificación

PAR-3 realiza una comprobación estática de
patrones prohibidos en las pruebas parciales.

PAR-5 comprueba el registro de detección de
defectos en el plan de pruebas.

La detección efectiva de los defectos se
respalda adicionalmente mediante las diez
ejecuciones de verificar_defectos.py y sus
correspondientes pruebas de regresión.

Los resultados permiten confirmar que las
funcionalidades cubiertas por las pruebas
existentes y las nuevas pruebas parciales
mantienen su comportamiento esperado.

## 17. Conclusiones y limitaciones

### 17.1. Cumplimiento de objetivos

Durante el Bloque 39 se implementó una estrategia
de pruebas parciales orientada a fortalecer la
calidad, confiabilidad y capacidad de mantenimiento
del MVP de ProjectPulse.

Se evaluaron nueve componentes funcionales
mediante pruebas aisladas, contratos, casos
límite y defectos introducidos deliberadamente.

### 17.2. Resultados finales

| Indicador | Resultado |
|---|---:|
| Componentes evaluados | 9 |
| Pruebas parciales superadas | 132/132 |
| Pruebas de regresión existentes superadas | 44/44 |
| Total de pruebas de regresión superadas | 176/176 |
| Mutaciones planificadas detectadas | 9/9 |
| Mutaciones adicionales detectadas | 1/1 |
| Tasa de detección de mutaciones | 100 % |
| Fallos funcionales provocados | 27 |
| Errores técnicos durante las mutaciones | 0 |
| Archivos sometidos a mutaciones | 7 |
| Comprobaciones de conservación | 10/10 |
| Criterios PAR cumplidos | 5/5 |

### 17.3. Aportes al proyecto

Las pruebas desarrolladas permiten:

- Detectar regresiones de manera temprana.
- Evaluar componentes de manera independiente.
- Reducir la dependencia de servicios externos
  durante las pruebas parciales.
- Proteger los contratos de entrada y salida.
- Fortalecer la validación de citas y fuentes.
- Comprobar mecanismos de seguridad documental.
- Resguardar la aprobación humana de prompts.
- Proteger las reglas de alertas de vencimiento.
- Detectar modificaciones involuntarias de datos.
- Facilitar futuras refactorizaciones.
- Mejorar la reproducibilidad de las pruebas.

### 17.4. Limitaciones

- Las pruebas parciales utilizan datos controlados
  y dependencias simuladas.
- No se ha medido la cobertura de líneas de código.
- La detección del 100 % corresponde únicamente
  a las diez mutaciones ejecutadas.
- La comprobación estática de aislamiento no
  garantiza por sí sola la ausencia de conexiones.
- La prueba con el Wi-Fi desconectado no descarta
  otras interfaces o comunicaciones locales.
- La inicialización diferida del RAG requiere
  validación complementaria con servicios reales.
- La configuración diferida de trazabilidad
  requiere comprobación en el entorno integrado.
- La validación de integridad documental permanece
  sin activación dentro de indexar_corpus().
- La imagen Docker aún no ha sido reconstruida
  con las refactorizaciones del Bloque 39.
- Las pruebas parciales no sustituyen las pruebas
  de integración ni las pruebas de extremo a extremo.

### 17.5. Continuidad hacia Gate 3

Los resultados obtenidos constituyen una base
para continuar con:

- Pruebas de extremo a extremo.
- Validación de escenarios funcionales.
- Evaluación de riesgos de la solución.
- Verificación integrada de seguridad.
- Consolidación de evidencias.
- Validación del despliegue contenerizado.
- Documentación técnica y transferencia.
- Preparación de la demostración final.

Las pruebas parciales deberán conservarse
como parte de la estrategia de regresión
del proyecto.

### 17.6. Estado de cierre técnico

El verificador de pruebas parciales confirma
el cumplimiento de los cinco criterios PAR.

Las pruebas existentes y las nuevas pruebas
parciales mantienen resultados satisfactorios.

Las diez mutaciones fueron detectadas sin
errores técnicos y sin alterar los archivos
originales durante su ejecución.

El cierre técnico de los criterios PAR queda
validado, manteniendo las limitaciones y
comprobaciones complementarias identificadas
en este documento.

El registro detallado de diagnósticos se
complementará mediante docs/diagnosticos.md.
