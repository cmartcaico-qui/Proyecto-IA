# Registro de ejecución

<!-- AUTO:INICIO -->
## Ejecución

| Campo | Valor |
|---|---|
| Fecha (UTC) | 2026-12-18 23:51:51 |
| Commit del código | bbc523e (sin cambios) |
| Python | 3.13.16 |
| Imágenes | projectpulse:0.1 (healthy) |

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| API | real | FastAPI en Docker |
| Recuperación | real | ChromaDB y embeddings de Gemini |
| Modelo | real | gemini-3.1-flash-lite |
| Corpus documental | simulado | Tres documentos ficticios |
| Datos de compromisos | simulado | datos/compromisos.json |
| Trazabilidad | real | Registro de eventos, tokens y costos |

## Resultados

- Escenarios: 26 de 26 cumplidos (por la API).
- Pruebas automáticas: 217 pasan, 0 fallan.
- Ajustes: 1 iteraciones, 1 conservadas (ver docs/bitacora_ajustes.md).

| Escenario | Categoría | Resultado |
|---|---|---|
| V-01 | disponibilidad | pasa |
| V-02 | consulta documental | pasa |
| V-03 | gestion de compromisos | pasa |
| V-04 | gestion de compromisos | pasa |
| V-05 | fuera de alcance | pasa |
| I-01 | error esperado | pasa |
| I-02 | error esperado | pasa |
| I-03 | error esperado | pasa |
| I-04 | error esperado | pasa |
| I-05 | error esperado | pasa |
| I-06 | error esperado | pasa |
| I-07 | error esperado | pasa |
| I-08 | error esperado | pasa |
| E-14 | frecuente | pasa |
| E-15 | frecuente | pasa |
| E-16 | variante | pasa |
| E-17 | compuesta | pasa |
| E-18 | seguridad | pasa |
| E-19 | control | pasa |
| E-20 | compuesta | pasa |
| E-21 | caso de borde | pasa |
| E-22 | caso de borde | pasa |
| E-23 | caso de borde | pasa |
| E-24 | caso de borde | pasa |
| E-25 | caso de borde | pasa |
| E-26 | error esperado | pasa |
<!-- AUTO:FIN -->

## Qué se observó

ProjectPulse ejecutó satisfactoriamente los 26 escenarios de extremo
a extremo mediante su API y superó las 217 pruebas automatizadas.

Durante las etapas anteriores se identificó un defecto de
configuración en la imagen Docker que impedía registrar el consumo
del modelo. Este defecto fue corregido incorporando registro_rag.py
al Dockerfile y se comprobó posteriormente el registro de tokens
y costos.

También se observaron episodios aislados de latencia elevada en
consultas al modelo real. La variabilidad constituye un riesgo
operacional que requiere seguimiento.

Durante la construcción del verificador de evidencias se detectó
y corrigió una expresión regular que no reconocía los guiones
de los identificadores de los escenarios.

Se fortaleció la seguridad del servicio RAG mediante
la detección de instrucciones sospechosas en las preguntas del
usuario, antes de la recuperación documental.

Se incorporaron cuatro pruebas automatizadas de inyección directa,
aumentando la cobertura de 213 a 217 pruebas aprobadas.

Se verificó el bloqueo desde la API real y su correspondiente
trazabilidad, sin observar eventos de recuperación documental ni
generación asociados a la consulta bloqueada.

En dos corridas consecutivas se obtuvieron 26 de 26 escenarios
cumplidos, con iguales resultados de evaluación.

Se actualizaron el README y la documentación de los
endpoints, utilizando doce peticiones y respuestas reales obtenidas
desde ProjectPulse en Docker.

La documentación contempla consultas válidas, errores esperados,
abstención, seguimiento de compromisos y controles de seguridad.

Se realizó satisfactoriamente el ensayo de transferencia de
ProjectPulse desde una copia limpia del repositorio, utilizando
una imagen Docker independiente y un volumen vectorial nuevo.

Se reconstruyeron los diez fragmentos del corpus original y se
verificó la persistencia sin duplicación de documentos.

La API de transferencia superó los 26 escenarios end-to-end
en dos corridas con iguales resultados de evaluación.

## Qué no se probó

La ejecución utilizó Gemini real, ChromaDB y FastAPI en Docker,
sin componentes de respaldo. El corpus documental y los datos
de compromisos corresponden a información ficticia.

No se evaluó el funcionamiento con documentos reales de clientes,
múltiples usuarios concurrentes, grandes volúmenes de información
ni una interfaz web independiente.

Los controles de inyección fueron evaluados sobre patrones
conocidos y no garantizan una protección universal.

El registro tampoco demuestra el cumplimiento sostenido de los
objetivos de latencia ni constituye una auditoría integral de
seguridad o privacidad.

El verificador de ejecución del Bloque 40 obtuvo anteriormente
3 de 5 comprobaciones. Las limitaciones correspondieron a la cantidad
de iteraciones documentadas y a la diferencia entre la cobertura
de la última iteración conservada y los escenarios finales.

La ejecución actual no acredita por sí sola la resolución de
esas dos comprobaciones pendientes.

La prueba de transferencia fue realizada por la autora en el
mismo computador, mediante un entorno contenerizado independiente.

No se realizó una instalación por parte de un evaluador externo
en otro computador ni se midió el tiempo integral de transferencia
incluyendo las incidencias y configuraciones manuales.

## Siguiente paso

Preparar la demostración del proyecto, utilizando
las funcionalidades implementadas y las evidencias de calidad,
seguridad, documentación y reproducibilidad obtenidas.

Como evolución posterior al proyecto académico, se contempla
la incorporación controlada de fuentes operativas autorizadas
y nuevas funcionalidades de seguimiento de programas B2U.