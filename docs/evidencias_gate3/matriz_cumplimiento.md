# Matriz de cumplimiento — ProjectPulse Gate 3

**Autora:** Cecilia Martínez Caico

**Proyecto:** ProjectPulse

**Programa:** Especialización en Desarrollo con IA Generativa — Accenture

**Versión:** 0.1.0

## 1. Evaluación de requerimientos

| ID | Requerimiento | Implementación y evidencia | Estado |
|---|---|---|---|
| R1 | Aplicación funcional | Instalación mediante README, ejecución Docker, prueba de transferencia, dashboard web funcional y 26 escenarios end-to-end cumplidos. | Validado |
| R2 | Uso de LangChain | ChatGoogleGenerativeAI, ChatPromptTemplate, retriever, cadenas LCEL y StrOutputParser. | Cumplido |
| R3 | Al menos dos técnicas de integración | Cadenas LCEL y RAG integrados en el servicio operativo. Prototipos de agentes desarrollados como antecedentes. | Cumplido |
| R4 | Llamada al LLM con prompts | Separación de roles system y human, prompt aprobado y procesamiento de respuesta como texto. | Validado |
| R5 | Prevención de prompt injection | Separación de roles, delimitación explícita y detección previa de patrones sospechosos. Pruebas automatizadas y ataques bloqueados mediante API e interfaz web. | Validado |
| R6 | Corpus, indexación y búsqueda | Tres documentos simulados, diez chunks persistidos, indexación repetida sin duplicación y búsqueda semántica con seis fragmentos recuperados. | Validado |
| R7 | API | FastAPI, endpoints /salud y /health, consultas RAG, gestión de compromisos, Pydantic, errores JSON, documentación OpenAPI e integración del frontend mediante Nginx. | Validado |
| R8 | Pruebas | 232 pruebas automatizadas aprobadas. Los casos unitarios de procesamiento utilizan componentes simulados. Las ejecuciones end-to-end se realizan por separado. Seis comprobaciones manuales del frontend documentadas. | Validado |
| R9 | Documentación | README de instalación, arquitectura de componentes, flujo de consulta, decisiones técnicas, documentación de endpoints y registro de validación del frontend. | Cumplido |
| R10 | Manejo de secretos | Credenciales excluidas de Git y de la imagen Docker. Plantilla sin valores sensibles. Auditoría de 468 objetos Git sin coincidencias con los patrones evaluados. | Validado dentro del alcance evaluado |
| R11 | Docker | Dockerfiles de backend y frontend, Docker Compose, usuario sin privilegios en el backend, Nginx y volúmenes independientes para ChromaDB y observabilidad. | Validado |
| R12 | Observabilidad | Un registro JSONL por consulta RAG, latencias por etapa, tokens, costos estimados, trazabilidad y persistencia verificada. | Validado con salvedad |
| R13 | Video demostrativo | Demostración de Docker, consulta documental, bloqueo de inyección y registros de observabilidad. | Pendiente |

## 2. Índice de evidencias

| Requerimientos | Evidencia |
|---|---|
| R1, R11 | [Prueba de transferencia](docker/registro_transferencia.md) |
| R2, R3, R4 | [README y arquitectura](../../README.md) |
| R4, R5 | [Validación de seguridad](validacion_seguridad.md) |
| R4 | [Pruebas de prompts](../../tests/parciales/test_prompt_rag.py) |
| R5 | [Pruebas de seguridad](../../tests/parciales/test_seguridad.py) |
| R5 | [Pruebas de procesamiento RAG](../../tests/parciales/test_procesamiento_rag.py) |
| R6 | [Validación de recuperación](validacion_recuperacion.md) |
| R6 | [Pruebas de indexación](../../tests/parciales/test_indexacion.py) |
| R7 | [Documentación de endpoints](../endpoints.md) |
| R7 | [Pruebas de la API](../../tests/test_api_projectpulse.py) |
| R7 | [Pruebas de disponibilidad](../../tests/test_salud.py) |
| R8 | [Pruebas automatizadas](../../tests/) |
| R9 | [README del proyecto](../../README.md) |
| R9 | [Decisiones de arquitectura](../decision-arquitectura.md) |
| R10 | [Validación de secretos](validacion_secretos.md) |
| R11 | [Registro de contenerización](docker/registro_contenerizacion.md) |
| R12 | [Validación de observabilidad](validacion_observabilidad.md) |
| R12 | [Pruebas de observabilidad](../../tests/parciales/test_metricas_consulta.py) |
| R1, R5, R7, R8, R9, R11 | [Validación del frontend](validacion_frontend.md) |
| R13 | Enlace a la demostración pendiente de incorporación. |

## 3. Resultados de validación

| Indicador | Resultado |
|---|---|
| Pruebas automatizadas | 232 de 232 |
| Escenarios end-to-end | 26 de 26 |
| Comprobaciones manuales del frontend | 6 de 6 |
| Repetibilidad funcional | Confirmada en dos corridas |
| Pruebas automatizadas de inyección directa | 9 de 9 |
| Variantes adicionales de inyección verificadas mediante API | 5 de 5 |
| Pruebas específicas de observabilidad | 5 de 5 |
| Consultas reales de observabilidad | 3 de 3 |
| Archivos JSONL conservados tras recrear Docker | 2 de 2 |
| Documentos indexados | 3 |
| Fragmentos indexados | 10 |
| Fragmentos recuperados por consulta | Hasta 6 |
| Objetos Git auditados | 468 |
| Coincidencias con patrones de secretos evaluados | 0 |

## 4. Salvedades y decisiones de diseño

### R12 — Privacidad

El requerimiento solicita registrar la pregunta. ProjectPulse almacena su huella SHA-256 truncada y longitud en lugar del texto íntegro, para reducir la exposición de información.

Esta diferencia respecto del requisito literal se encuentra documentada. La huella no garantiza anonimización absoluta.

### R10 — Alcance de auditoría

La ausencia de coincidencias con los patrones evaluados no constituye una certificación integral de seguridad ni garantiza la inexistencia de secretos de formatos desconocidos.

### Reproducibilidad

La instalación desde una copia independiente del repositorio fue verificada durante la prueba de transferencia anterior, antes de incorporar el frontend.

La versión con frontend fue validada en el entorno principal mediante Docker Compose. No se ha repetido aún la transferencia completa de esta nueva versión.

### Verificador de ejecución

Resultado actualizado: 4 de 5 comprobaciones cumplidas.

El criterio EJE-2 permanece incumplido porque ninguna
iteración aumentó el número de escenarios aprobados,
aunque se realizaron mejoras verificables de seguridad
y observabilidad.
