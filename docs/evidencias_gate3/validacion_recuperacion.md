# Validación del corpus, indexación y recuperación documental — R6

## Objetivo

Demostrar que ProjectPulse dispone de un corpus documental propio y simulado, una indexación reproducible sin duplicación al reejecutarse y un mecanismo funcional de recuperación semántica.

## Configuración

| Componente | Configuración |
|---|---|
| Modelo de embeddings | gemini-embedding-001 |
| Base vectorial | ChromaDB |
| Chunk size | 350 |
| Chunk overlap | 50 |
| Fragmentos recuperados (k) | 6 |
| Documentos | 3 |
| Fragmentos indexados | 10 |
| Persistencia | Volumen Docker projectpulse_chroma |

## Corpus documental

- acta_reunion_01.txt
- acta_reunion_02.txt
- informe_avance_01.txt

Los documentos contienen información ficticia sobre un programa educativo de prueba, sus compromisos, responsables, indicadores y riesgos.

## Validación de indexación

Se ejecutó dos veces el comando:

`docker compose exec -T api python src/indexar_projectpulse.py`

| Indicador | Primera ejecución | Segunda ejecución |
|---|---:|---:|
| Chunks existentes | 10 | 10 |
| Documentos nuevos | 0 | 0 |
| Total de chunks | 10 | 10 |

Resultado: no se duplicaron documentos ni fragmentos al repetir la indexación.

La creación inicial del índice a partir de un volumen vacío fue validada anteriormente durante la prueba de transferencia de ProjectPulse.

## Búsqueda semántica

Pregunta evaluada:

¿Quién debe revisar las actividades CORE pendientes?

Se ejecutó una búsqueda mediante `similarity_search` con k=6, sin llamar al modelo generativo.

| Fragmento | Fuente | Contenido relevante |
|---|---|---|
| 1 | acta_reunion_02.txt | Riesgo asociado a actividades CORE pendientes. |
| 2 | acta_reunion_02.txt | Responsable y plazo de revisión de actividades CORE. |
| 3 | acta_reunion_01.txt | Compromisos de asistencia y certificación. |
| 4 | informe_avance_01.txt | Alertas relacionadas con certificación. |
| 5 | informe_avance_01.txt | Estado de los compromisos. |
| 6 | acta_reunion_01.txt | Riesgos y estado previo de avance. |

Evidencia recuperada en el fragmento 2:

> El equipo de instrucción deberá revisar las actividades CORE pendientes antes del 2 de diciembre de 2026.

Resultado: se recuperaron seis fragmentos, incluyendo la evidencia documental que permite responder correctamente la pregunta.

## Limitaciones

- No todos los fragmentos recuperados tienen la misma relevancia.
- La indexación incremental identifica documentos existentes mediante su nombre. La modificación de documentos ya indexados requiere una estrategia de actualización adicional.
- La validación utiliza un corpus reducido y ficticio.
- No constituye una evaluación exhaustiva de la precisión de recuperación.

## Conclusión

ProjectPulse cumple el requerimiento R6 mediante un corpus propio de tres documentos simulados, indexación sin duplicación al reejecutarse y recuperación semántica de fragmentos documentales verificables.