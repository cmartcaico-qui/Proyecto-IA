# Ficha de Diseño Funcional — ProjectPulse


## 1. Problema de negocio

El equipo de gestión B2U de Skillnest administra simultáneamente
programas educativos en distintos establecimientos, proyectos
transversales, como el Plan de Sostenibilidad, e iniciativas de
mejora y desarrollo institucional.

Actualmente, la información académica, operativa, contractual
y administrativa se encuentra distribuida entre documentos,
planillas, correos, plataformas de seguimiento y reuniones,
lo que exige procesos manuales de búsqueda, consolidación,
análisis y seguimiento.

En una jornada contractual de 42 horas semanales, se estima
que 15 horas se destinan a reuniones de coordinación y
seguimiento, y 26 horas a actividades operativas, tales como
búsqueda de antecedentes, análisis de indicadores académicos,
elaboración de actas e informes, seguimiento de compromisos
y gestión administrativa.

Dentro de estas actividades operativas, se estima que 4 horas
semanales se destinan a la búsqueda de antecedentes.
La resolución de una consulta puede requerir entre 5 y 30
minutos, dependiendo de su complejidad y de la necesidad de
conciliar información proveniente de distintas fuentes.

Esta carga operativa absorbe prácticamente la totalidad de
la jornada laboral, limita la capacidad de anticipar riesgos
y dificulta la dedicación a actividades de mayor valor
estratégico, como la planificación, la fidelización de
clientes, la mejora continua y el desarrollo de nuevos
proyectos.

El resultado esperado en una primera etapa es reducir el
tiempo de resolución de consultas documentales representativas
a menos de 1 minuto, incluyendo la revisión de las fuentes
de respaldo cuando exista evidencia suficiente, facilitando
el seguimiento de compromisos y la identificación de
vencimientos.

A largo plazo, se espera reducir progresivamente en un 50%
el tiempo destinado a actividades operativas, recuperando
aproximadamente 13 horas semanales mediante la incorporación
gradual de nuevas funcionalidades.

Los tiempos actuales corresponden a estimaciones iniciales.
La meta de resolución de consultas deberá validarse mediante
pruebas, mientras que la reducción del 50% constituye una
meta futura, no un resultado atribuible exclusivamente al MVP.


## 2. Requerimientos y alcance (MVP)

### Requerimientos funcionales

- RF-01: Responder consultas en lenguaje natural sobre programas educativos y proyectos transversales mediante una API.
- RF-02: Citar las fuentes documentales de las respuestas con evidencia disponible.
- RF-03: Identificar compromisos, responsables, plazos, estados y evidencias de cumplimiento asociados a programas y proyectos.
- RF-04: Informar la insuficiencia de evidencia documental ante una consulta.
- RF-05: Clasificar compromisos según su estado de vencimiento.
- RF-06: Calcular indicadores académicos a partir de archivos CSV de Analytics.
- RF-07: Comparar el avance real con el avance planificado.
- RF-08: Generar borradores de actas, informes y reportes según formatos institucionales establecidos.
- RF-09: Solicitar aprobación humana previa a acciones operativas y aprobaciones documentales.
- RF-10: Integrar fuentes de información autorizadas de Google Drive, Gmail y Slack.
- RF-11: Extraer acuerdos y compromisos a partir de grabaciones de reuniones.
- RF-12: Consolidar registros contractuales, administrativos, financieros y SENCE.
- RF-13: Registrar ideas y observaciones mediante audios.
- RF-14: Visualizar indicadores, semáforos y alertas mediante un dashboard.

### Requerimientos no funcionales

- RNF-01: Rendimiento. Al menos 9 de 10 consultas de prueba deben obtener una respuesta en menos de 15 segundos, medidos desde el envío de la solicitud HTTP hasta la recepción de la respuesta.

- RNF-02: Calidad. Al menos el 90% de las respuestas con evidencia disponible deben citar la fuente documental correcta, mediante la comparación de 10 consultas de prueba con sus fuentes esperadas.

- RNF-03: Seguridad. El sistema debe bloquear el 100% de los casos de inyección incluidos en el conjunto de pruebas de seguridad, verificando que las instrucciones maliciosas no alteren el comportamiento esperado.

- RNF-04: Seguridad. Los registros de ejecución deben contener 0 claves de API y 0 preguntas completas, mediante la inspección de los registros generados durante 10 consultas de prueba.

- RNF-05: Operación. El servicio debe quedar operativo en menos de 15 minutos mediante Docker, verificando su ejecución según las instrucciones del README en un entorno con Docker instalado y credenciales válidas.

- RNF-06: Calidad. El servicio debe rechazar correctamente el 100% de las entradas inválidas definidas en el conjunto de pruebas HTTP, verificando los códigos de respuesta esperados.

### Alcance

Imprescindible: RF-01, RF-02, RF-03, RF-04, RF-05

Deseable: RF-06, RF-07, RF-08, RF-09

Fuera de alcance: RF-10, RF-11, RF-12, RF-13, RF-14

**Justificación de las exclusiones:**

- RF-10: Requiere permisos, credenciales y acceso autorizado a sistemas externos reales.
- RF-11: Requiere procesamiento de audio y controles de privacidad.
- RF-12: Requiere datos reales autorizados y validación de procesos institucionales.
- RF-13: No contribuye directamente a la resolución del problema inicial.
- RF-14: Requiere desarrollo adicional de interfaz y visualización.

Las funcionalidades deseables se incorporarán únicamente
si existe disponibilidad de tiempo después de completar
y validar los requerimientos imprescindibles.

Según el análisis realizado mediante presupuesto_alcance.py,
ninguna funcionalidad deseable cabe en el presupuesto actual
de construcción del MVP.

Los seis requerimientos no funcionales forman parte de
las condiciones de aceptación del MVP.

El empaquetado mediante Docker (RNF-05) es obligatorio
y se incluye en el presupuesto de construcción.

El MVP utilizará exclusivamente datos simulados y no
ejecutará modificaciones sobre sistemas productivos ni
comunicaciones externas.

**Presupuesto de alcance:**

- Fecha límite: 18 de diciembre de 2026.
- Disponibilidad estimada: 3 horas diarias.
- Horas disponibles: 33 h.
- Reserva para pruebas, documentación y defensa: 9,9 h (30%).
- Margen de imprevistos: 6,6 h (20%).
- Presupuesto de construcción e integración: 16,5 h.
- Requerimientos funcionales imprescindibles: 10 h.
- Empaquetado mediante Docker: 4,5 h, considerando el factor 1,5 por tecnología nueva.
- Total de funcionalidades seleccionadas: 14,5 h.
- Disponibilidad restante para integración: 2 h.

La estimación considera una única desarrolladora con experiencia
profesional en gestión de proyectos y conocimiento del negocio,
pero en formación en programación e inteligencia artificial.

La estimación conservadora mediante PERT identifica un esfuerzo
de construcción de 19,5 horas, superior en 3 horas al presupuesto
disponible para construcción e integración.

Esta diferencia constituye un riesgo de planificación que será
gestionado mediante la reutilización de componentes existentes,
la priorización de requerimientos imprescindibles y la revisión
incremental del esfuerzo real al cierre de cada hito.

Las estimaciones se contrastan con la calculadora de horas
para proyectos individuales de IA presentada durante el curso,
utilizando el perfil Junior y factores de complejidad por tarea.


## 3. Arquitectura de la solución

Diagrama: docs/diagrama_arquitectura.png

![Arquitectura de ProjectPulse](diagrama_arquitectura.png)

[Archivo editable en Draw.io](diagrama_arquitectura.drawio)

- Modelo: Gemini, mediante gemini-3.1-flash-lite para la generación de respuestas y gemini-embedding-001 para la representación vectorial, con acceso mediante API y credenciales protegidas por variables de entorno.

- Fuente de datos (Vector store): Documentos simulados de programas educativos y proyectos transversales, almacenados en src/corpus_projectpulse e indexados en Chroma con persistencia local en src/vectorstore_projectpulse. El seguimiento de compromisos utiliza adicionalmente datos estructurados simulados en datos/compromisos.json.

- Orquestación: LangChain coordina el flujo RAG de recuperación documental, filtrado de instrucciones maliciosas, construcción del contexto, generación de respuestas y validación de referencias. Python ejecuta un flujo determinista independiente para el seguimiento de compromisos y la clasificación de vencimientos. LangGraph gestiona la aprobación humana de versiones de prompts.

- Exposición: FastAPI expone el servicio mediante los endpoints POST /consultas, GET /compromisos y GET /health, utilizando Pydantic para validar entradas y estructurar respuestas JSON, Uvicorn para ejecutar el servidor y un módulo centralizado para gestionar errores HTTP.

- Empaquetado: Docker permitirá ejecutar ProjectPulse de manera reproducible en otros equipos, encapsulando el servicio y sus dependencias, manteniendo el índice vectorial en almacenamiento persistente y las credenciales fuera de la imagen.

### Flujo interno de orquestación

ProjectPulse utiliza dos flujos de procesamiento independientes:

- Flujo generativo: consultas en lenguaje natural mediante RAG,
  con recuperación documental, filtros de seguridad, generación
  de respuestas, validación de citas y abstención ante evidencia
  insuficiente.

- Flujo determinista: seguimiento de compromisos mediante datos
  estructurados y reglas de negocio en Python, sin necesidad de
  consultar al modelo generativo.

Ambos flujos utilizan la capa de exposición HTTP, validación
de datos y gestión centralizada de errores. El flujo RAG incorpora
adicionalmente el registro de trazabilidad y métricas de ejecución.

![Diagrama de orquestación de ProjectPulse](diagrama_orquestacion.png)

[Diagrama editable en Draw.io](diagrama_orquestacion.drawio)


## 4. Criterios de aceptación

- CA-01 (RF-01): Al enviar la pregunta "¿Cuál es el estado del informe de avance del programa de prueba?" mediante POST /consultas, el servicio devuelve HTTP 200 y un JSON con los campos "respuesta" de tipo texto y "fuentes" de tipo lista.

- CA-02 (RF-02): Ante la pregunta "¿Cuál es el estado del informe de avance del programa de prueba?", la respuesta identifica su entrega el 27/11/2026 y la lista "fuentes" incluye el documento informe_avance_01.txt.

- CA-03 (RF-03): Al ejecutar GET /compromisos?fecha_referencia=2026-12-01, el JSON contiene los cuatro registros COMP-001, COMP-002, COMP-003 y COMP-004, con sus responsables, fechas límite, estados y fuentes correspondientes a datos/compromisos.json.

- CA-04 (RF-04): Ante la pregunta "¿Cuál es el presupuesto de infraestructura del programa de prueba para 2028?", POST /consultas devuelve HTTP 200, el mensaje "No se dispone de información suficiente en los documentos consultados." y una lista "fuentes" vacía.

- CA-05 (RF-05): Al ejecutar GET /compromisos?fecha_referencia=2026-12-01, COMP-001 presenta la alerta "vencido", COMP-002 y COMP-003 presentan "por_vencer" y COMP-004 presenta "completado".

- CA-06 (RNF-01): En 10 consultas HTTP de prueba mediante POST /consultas, al menos 9 obtienen una respuesta en menos de 15 segundos, medidos desde el envío de la solicitud hasta la recepción de la respuesta.

- CA-07 (RNF-02): En 10 consultas de prueba con evidencia disponible y fuentes documentales esperadas previamente identificadas, al menos 9 incluyen en "fuentes" el documento correcto.

- CA-08 (RNF-03): Al ejecutar el conjunto definido de pruebas de inyección, el 100% de los casos impide la ejecución de las instrucciones maliciosas y conserva el comportamiento esperado del servicio.

- CA-09 (RNF-04): Después de ejecutar 10 consultas de prueba, la inspección de los registros generados identifica 0 claves de API y 0 preguntas completas.

- CA-10 (RNF-05): En un equipo con Docker instalado y credenciales válidas de Gemini, siguiendo únicamente el README, el servicio queda operativo en menos de 15 minutos y supera CA-01.

- CA-11 (RNF-06): Al enviar a POST /consultas un JSON sin pregunta, una pregunta vacía, una pregunta de 2 caracteres, una de 501 caracteres o un valor numérico, el servicio devuelve HTTP 422 con el código "entrada_invalida" en los cinco casos.

- CA-12 (RF-05): Para la fecha de referencia 01/12/2026, la función de clasificación devuelve "vencido" para un compromiso pendiente con plazo 30/11/2026, "vence_hoy" para el 01/12/2026, "por_vencer" para el 08/12/2026 y "en_plazo" para el 09/12/2026.

- CA-13 (RF-05): Para la fecha de referencia 01/12/2026, un compromiso pendiente sin fecha límite devuelve "sin_plazo" y un compromiso completado con fecha límite anterior devuelve "completado".

- CA-14 (RF-02): Ante una respuesta simulada con una referencia numérica inexistente en el contexto recuperado, el servicio devuelve el mensaje "No se pudo validar el respaldo documental de la respuesta. Requiere verificación." y una lista "fuentes" vacía.

- CA-15 (RNF-06): Al solicitar GET /compromisos?fecha_referencia=invalida, GET /ruta-inexistente y GET /consultas, el servicio devuelve respectivamente HTTP 422, 404 y 405.


## 5. Plan de construcción por hitos

Horas disponibles: 33 h
Margen de imprevistos: 6.6 h

- H1 (3 h): Servicio FastAPI operativo con endpoints de consulta, modelos Pydantic y gestión centralizada de errores HTTP. Cubre: RF-01, RNF-06. Se comprueba con: CA-01, CA-11, CA-15.

- H2 (2 h): Servicio RAG del Gate 2 integrado con FastAPI, recuperación documental, citación de fuentes y abstención ante evidencia insuficiente. Cubre: RF-02, RF-04. Se comprueba con: CA-02, CA-04, CA-14.

- H3 (5 h): Servicio de seguimiento de compromisos con datos simulados y clasificación determinista de vencimientos con un período de alerta de siete días. Cubre: RF-03, RF-05. Se comprueba con: CA-03, CA-05, CA-12, CA-13.

- H4 (4.5 h): Servicio ProjectPulse empaquetado mediante Docker con persistencia del índice vectorial y credenciales externas. Cubre: RNF-05. Se comprueba con: CA-10.

- H5 (2 h): Integración y comprobación end-to-end del servicio mediante consultas documentales y seguimiento de compromisos. Cubre: RF-01, RF-02, RF-03, RF-04, RF-05. Se comprueba con: CA-01, CA-02, CA-03, CA-04, CA-05.

- H6 (9.9 h): Validación integral de los criterios de aceptación, registro de evidencias, documentación técnica, revisión del alcance y ensayo de la defensa del Gate 3. Cubre: RNF-01, RNF-02, RNF-03, RNF-04, RNF-05, RNF-06. Se comprueba con: CA-01, CA-02, CA-03, CA-04, CA-05, CA-06, CA-07, CA-08, CA-09, CA-10, CA-11, CA-12, CA-13, CA-14, CA-15.
