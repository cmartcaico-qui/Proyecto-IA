# Registro de ejecución

<!-- AUTO:INICIO -->
## Ejecución

| Campo | Valor |
|---|---|
| Fecha (UTC) | 2026-12-18 19:10:26 |
| Commit del código | 5cf3446 (sin cambios) |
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
- Pruebas automáticas: 213 pasan, 0 fallan.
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
a extremo mediante su API y superó las 213 pruebas automatizadas.

Durante las ejecuciones anteriores se identificó un defecto de
configuración en la imagen Docker que impedía registrar el consumo
del modelo. Este defecto fue corregido incorporando registro_rag.py
al Dockerfile y se comprobó posteriormente el registro de tokens
y costos.

También se observaron episodios aislados de latencia elevada en
consultas al modelo real. Aunque las ejecuciones posteriores
cumplieron los escenarios, esta variabilidad constituye un riesgo
operacional que requiere seguimiento.

Durante la construcción del verificador de evidencias se detectó
y corrigió una expresión regular que no reconocía los guiones
de los identificadores de los escenarios.

## Qué no se probó

La ejecución utilizó Gemini real, ChromaDB y FastAPI en Docker,
sin componentes de respaldo. Sin embargo, el corpus documental
y los datos de compromisos corresponden a información ficticia.

No se evaluó el funcionamiento con documentos reales de clientes,
múltiples usuarios concurrentes, grandes volúmenes de información
ni una interfaz web independiente.

El registro tampoco demuestra el cumplimiento sostenido de los
objetivos de latencia ni constituye una auditoría integral de
seguridad.

El verificador de ejecución del Bloque 40 obtuvo 3 de 5
comprobaciones. Las limitaciones corresponden a la cantidad de
iteraciones documentadas y a la diferencia entre la cobertura
de la última iteración conservada y los escenarios finales.
Por lo tanto, el prerrequisito de 5 de 5 comprobaciones de
Learning permanece parcialmente cumplido.

## Siguiente paso

Construir y ejecutar la matriz de pruebas funcionales y de
seguridad de la Unidad 3.5, reutilizando los escenarios existentes
e incorporando casos específicos de alucinación, inyección de
instrucciones y fuga de información.
