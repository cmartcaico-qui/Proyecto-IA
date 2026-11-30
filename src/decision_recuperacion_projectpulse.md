# Evaluación y decisión de recuperación RAG — ProjectPulse

## Objetivo

Evaluar la calidad de recuperación documental de ProjectPulse para seleccionar una configuración que equilibre precisión y exhaustividad.

## Configuración experimental

- Base vectorial: Chroma.
- Modelo de embeddings: `gemini-embedding-001`.
- Corpus: tres documentos ficticios de seguimiento de proyectos.
- Total de fragmentos: 10.
- Chunk size: 350 caracteres.
- Chunk overlap: 50 caracteres.
- Casos de recuperación: 7 consultas con evidencia documental.
- Ground Truth: fragmentos relevantes identificados mediante revisión manual.
- Configuraciones evaluadas: k=3, k=5, k=7 y k=10.

## Resultados experimentales

| k | Precisión | Recall | F1 |
|---|---:|---:|---:|
| 3 | 0.429 | 0.664 | 0.465 |
| 5 | 0.429 | 0.900 | 0.529 |
| 7 | 0.327 | 0.936 | 0.448 |
| 10 | 0.257 | 1.000 | 0.384 |

Las métricas corresponden a promedios por consulta obtenidos mediante la ejecución del recuperador real de Chroma.

## Decisión técnica

Se selecciona k=5 para el pipeline RAG de ProjectPulse debido a que presenta el mayor F1 promedio (0.529), mantiene una precisión de 0.429 y alcanza una exhaustividad de 0.900.

En comparación con k=3, aumenta significativamente la recuperación de evidencia relevante sin reducir la precisión.

Las configuraciones k=7 y k=10 incrementan la exhaustividad, pero también incorporan más fragmentos irrelevantes y reducen el equilibrio entre ambas métricas.

## Limitaciones

- El corpus experimental es reducido y está compuesto por documentos ficticios.
- La relevancia documental fue definida mediante revisión manual.
- La configuración seleccionada deberá reevaluarse cuando aumente el volumen documental.
- Las métricas de recuperación no garantizan por sí solas la corrección factual de las respuestas generadas.
- La consulta sin evidencia documental se excluye de los promedios y se evalúa separadamente como caso de abstención.

## Mejoras futuras

- Recuperación adaptativa según la complejidad de la consulta.
- Incorporación de metadatos temporales.
- Evaluación con un corpus más amplio.
- Comparación de diferentes tamaños de fragmentación.
- Evaluación de técnicas de reranking.
- Medición del impacto de k sobre latencia y consumo de tokens.

## Evidencias

- `casos_evaluacion_projectpulse.py`
- `evaluador_rag.py`
- `evaluar_recuperacion_projectpulse.py`
- `resultados_recuperacion_projectpulse.json`

## Conclusión

La selección de k=5 se fundamenta en resultados experimentales obtenidos sobre el corpus propio de ProjectPulse y no en una elección arbitraria.