# Ficha de Diseño Funcional — ProjectPulse

## 1. Problema de negocio

El equipo de gestión B2U de Skillnest administra simultáneamente
programas educativos en distintos establecimientos, además de
proyectos transversales, como el Plan de Sostenibilidad, e
iniciativas de mejora y desarrollo institucional.

La información académica, operativa, contractual y administrativa
se encuentra distribuida entre documentos, planillas, correos,
plataformas de seguimiento y reuniones.

En una jornada contractual de 42 horas semanales, se estima que
15 horas se destinan a reuniones de coordinación y seguimiento,
y 26 horas a actividades operativas, tales como búsqueda de
antecedentes, procesamiento y análisis de indicadores académicos,
elaboración de actas e informes, seguimiento de compromisos y
gestión administrativa.

Estas actividades absorben prácticamente la totalidad de la
jornada, dificultando la dedicación a proyectos transversales,
planificación estratégica, fidelización de clientes, mejora
continua y desarrollo de nuevas iniciativas, pudiendo generar
una sobrecarga laboral.

Se espera reducir progresivamente en un 50% el tiempo destinado
a las actividades operativas, recuperando aproximadamente 13 horas
semanales, fortaleciendo la trazabilidad de los compromisos,
la detección temprana de riesgos y la toma de decisiones basada
en evidencia.


## 2. Requerimientos y alcance (MVP)

### Requerimientos funcionales

- RF-01: Realizar consultas en lenguaje natural sobre programas educativos y proyectos transversales mediante una API.
- RF-02: Entregar respuestas respaldadas por fuentes documentales verificables.
- RF-03: Consultar compromisos, responsables, plazos, estados y evidencias de cumplimiento asociados a programas y proyectos.
- RF-04: Informar cuando no exista evidencia documental suficiente para responder.
- RF-05: Identificar compromisos atrasados y próximos a vencer.
- RF-06: Procesar archivos CSV de Analytics y calcular indicadores académicos.
- RF-07: Comparar el avance real con el avance planificado.
- RF-08: Generar borradores de actas, informes y reportes utilizando formatos institucionales establecidos.
- RF-09: Solicitar validación humana antes de aprobar documentos o ejecutar acciones operativas.
- RF-10: Integrar fuentes de información autorizadas de Google Drive, Gmail y Slack.
- RF-11: Grabar y transcribir reuniones para extraer acuerdos y compromisos.
- RF-12: Gestionar convenios, contratos, horas de instructores, pagos, órdenes de compra e identificadores SENCE.
- RF-13: Registrar ideas y observaciones mediante audios.
- RF-14: Visualizar indicadores, semáforos y alertas mediante un dashboard.

### Requerimientos no funcionales

- RNF-01: Al menos 9 de 10 consultas de prueba deben responderse en menos de 15 segundos.
- RNF-02: Al menos 9 de 10 consultas con evidencia disponible deben citar la fuente documental correcta.
- RNF-03: Bloquear el 100% de los casos de inyección incluidos en el conjunto de pruebas de seguridad.
- RNF-04: En los registros de 10 consultas de prueba deben existir 0 claves de API y 0 preguntas completas expuestas.
- RNF-05: El servicio debe poder ejecutarse mediante Docker siguiendo el README en menos de 15 minutos, en un entorno con Docker instalado.
- RNF-06: Rechazar correctamente el 100% de las entradas inválidas del conjunto de pruebas HTTP.

### Alcance

Imprescindible: RF-01, RF-02, RF-03, RF-04, RF-05

Deseable: RF-06, RF-07, RF-08, RF-09

Fuera de alcance: RF-10, RF-11, RF-12, RF-13, RF-14 (se aplazan para etapas posteriores debido a su complejidad, dependencias externas y necesidad de gestionar datos reales autorizados).


## 3. Arquitectura de la solución

Diagrama: docs/diagrama_arquitectura.png

- Modelo: Gemini, utilizando gemini-3.1-flash-lite para la generación de respuestas y gemini-embedding-001 para la representación vectorial de los documentos. Las credenciales se gestionan mediante variables de entorno.

- Vector store: Chroma, con persistencia local en src/vectorstore_projectpulse, para almacenar y recuperar fragmentos documentales relacionados con las consultas.

- Orquestación: LangChain coordina la recuperación documental, el filtrado de instrucciones maliciosas, la construcción del contexto, la generación de respuestas y la validación de citas. LangGraph permite gestionar la aprobación humana de las versiones de prompts.

- Exposición: FastAPI permitirá acceder a las funcionalidades de ProjectPulse mediante endpoints HTTP, utilizando Pydantic para definir y validar los modelos de entrada y salida.

- Empaquetado: Docker permitirá ejecutar el servicio de manera reproducible, manteniendo el índice vectorial en almacenamiento persistente y las credenciales fuera de la imagen del contenedor.


## 4. Criterios de aceptación
[PENDIENTE: se completa en el Bloque 34]


## 5. Plan de construcción por hitos
[PENDIENTE: se completa en el Bloque 34]
