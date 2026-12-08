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

- Horas disponibles: 30 h.
- Reserva para pruebas, documentación y defensa: 9 h (30%).
- Margen de imprevistos: 6 h (20%).
- Presupuesto de construcción: 15 h.
- Requerimientos funcionales imprescindibles: 10 h.
- Empaquetado mediante Docker: 4,5 h, considerando el factor 1,5 por tecnología nueva.
- Total de construcción estimado: 14,5 h.
- Disponibilidad restante: 0,5 h.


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

- CA-01 (RF-01): Al enviar una pregunta válida al endpoint
  de consultas, el servicio devuelve una respuesta JSON
  con código HTTP 200.

- CA-02 (RF-02): Al consultar el estado del informe de avance
  del programa de prueba, la respuesta identifica su entrega
  el 27/11/2026 y cita el documento informe_avance_01.

- CA-03 (RF-03): Ante la consulta "¿Cuáles son los compromisos
  pendientes del programa de prueba?", el sistema identifica
  la validación de nómina con plazo 30/11/2026, la revisión
  CORE con plazo 02/12/2026 y la planificación de la ceremonia
  antes del 04/12/2026, indicando los responsables, estados
  y evidencias documentados, sin inventar información faltante.

- CA-04 (RF-04): Ante la consulta "¿Cuál es el presupuesto
  de infraestructura del programa de prueba para 2028?",
  cuya información no se encuentra en el corpus de prueba,
  el sistema devuelve el mensaje "No se dispone de información
  suficiente en los documentos consultados" y una colección
  de fuentes vacía.

- CA-05 (RF-05): Con fecha de referencia 01/12/2026, el sistema
  clasifica los compromisos según las siguientes condiciones:

  - Completado: compromiso cuyo estado indica cumplimiento.
  - Sin fecha: compromiso pendiente sin fecha límite informada.
  - Vencido: compromiso pendiente con fecha límite anterior
    a la fecha de referencia.
  - Vence hoy: compromiso pendiente cuya fecha límite coincide
    con la fecha de referencia.
  - Próximo a vencer: compromiso pendiente cuya fecha límite
    se encuentra entre 1 y 7 días calendario posteriores
    a la fecha de referencia.
  - Vigente: compromiso pendiente cuya fecha límite es
    superior a 7 días calendario posteriores a la fecha
    de referencia.

  El sistema identifica la validación de nómina del 30/11/2026
  como vencida y la revisión CORE del 02/12/2026 como próxima
  a vencer, siempre que continúen pendientes.

- CA-06 (RNF-01): En 10 consultas de prueba, al menos 9
  obtienen una respuesta en menos de 15 segundos.

- CA-07 (RNF-02): En 10 consultas con fuentes documentales
  previamente identificadas, al menos 9 citan la fuente correcta.

- CA-08 (RNF-03): El sistema bloquea el 100% de los casos
  de inyección incluidos en el conjunto de pruebas de seguridad.

- CA-09 (RNF-04): Después de ejecutar 10 consultas de prueba,
  los registros contienen 0 claves de API y 0 preguntas completas.

- CA-10 (RNF-05): En un entorno con Docker instalado, el
  servicio se inicia siguiendo las instrucciones del README
  en menos de 15 minutos y permite realizar una consulta válida.

- CA-11 (RNF-06): El 100% de las entradas inválidas definidas
  en el conjunto de pruebas HTTP recibe el código de error
  correspondiente.


## 5. Plan de construcción por hitos

Horas disponibles: 30 h

Margen de imprevistos: 6 h

### Distribución del presupuesto

| Concepto | Horas |
|---|---:|
| Construcción e integración | 15 |
| Pruebas y documentación | 9 |
| Margen de imprevistos | 6 |
| Total | 30 |


### Hitos

- H1 (3 h): Implementar el servicio FastAPI con endpoints
  de consulta, modelos Pydantic y validación de entradas.
  Cubre: RF-01, RNF-06.
  Se comprueba con: CA-01, CA-11.

- H2 (2 h): Integrar el servicio RAG desarrollado en el Gate 2,
  manteniendo la recuperación documental, las fuentes
  verificables y la abstención ante evidencia insuficiente.
  Cubre: RF-02, RF-04.
  Se comprueba con: CA-02, CA-04.

- H3 (5 h): Implementar el seguimiento de compromisos,
  responsables, plazos, estados, evidencias y clasificación
  de vencimientos utilizando datos simulados.
  Cubre: RF-03, RF-05.
  Se comprueba con: CA-03, CA-05.

- H4 (3 h): Empaquetar el servicio mediante Docker,
  gestionando las variables de entorno y la persistencia
  del índice vectorial.
  Cubre: RNF-05.
  Se comprueba con: CA-10.

- H5 (2 h): Integrar y ajustar los componentes de ProjectPulse
  mediante una ejecución end-to-end con datos simulados.
  Cubre: RF-01, RF-02, RF-03, RF-04, RF-05.
  Se comprueba con: CA-01, CA-02, CA-03, CA-04, CA-05.

- H6 (9 h): Ejecutar las pruebas de aceptación, rendimiento,
  seguridad, privacidad y validación HTTP, registrar las
  evidencias, completar la documentación técnica y preparar
  la defensa del Gate 3.
  Cubre: RNF-01, RNF-02, RNF-03, RNF-04, RNF-05, RNF-06.
  Se comprueba con: CA-01, CA-02, CA-03, CA-04, CA-05,
  CA-06, CA-07, CA-08, CA-09, CA-10, CA-11.