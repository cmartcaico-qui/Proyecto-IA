# Validación de observabilidad — R12

## 1. Objetivo

Validar la trazabilidad, medición de rendimiento, consumo de tokens, costos estimados y persistencia de registros de ProjectPulse, conforme al requerimiento R12 del proyecto integrado.

## 2. Implementación

Se amplió el mecanismo de observabilidad desarrollado durante el Gate 2, conservando los registros técnicos existentes e incorporando un resumen consolidado por cada consulta procesada por el servicio RAG.

### Componentes modificados

| Componente | Responsabilidad |
|---|---|
| `src/metricas_consulta.py` | Almacenamiento de métricas independientes y medición de etapas mediante ContextVar y perf_counter. |
| `src/servicio_rag.py` | Coordinación del procesamiento y registro consolidado por consulta. |
| `src/logs_rag.py` | Captura de eventos, tokens, costos estimados y latencia del modelo. |
| `tests/parciales/test_metricas_consulta.py` | Pruebas automatizadas de observabilidad. |
| `Dockerfile` | Incorporación del módulo de métricas y creación del directorio de logs. |
| `compose.yml` | Persistencia de registros en un volumen independiente. |
| `.gitignore` y `.dockerignore` | Exclusión de registros operativos y respaldos. |

## 3. Registros de observabilidad

Se mantienen dos archivos JSONL:

- `logs_projectpulse.jsonl`: registro detallado de eventos técnicos.
- `resumen_consultas.jsonl`: un resumen consolidado por consulta procesada por el RAG.

Cada resumen contiene:

- Fecha y hora del evento.
- Identificador de trazabilidad.
- Huella y longitud de la pregunta.
- Huella del prompt autorizado.
- Estado de procesamiento.
- Cantidad de fuentes.
- Tipo de error, cuando corresponde.
- Latencia total.
- Latencias por etapa.
- Tokens de entrada, salida y totales del modelo.
- Tokens estimados de embeddings.
- Costos estimados de generación y embeddings.
- Indicador de bloqueo por inyección de instrucciones.

## 4. Medición de etapas

| Etapa | Descripción |
|---|---|
| seguridad_entrada | Detección de instrucciones sospechosas en la pregunta. |
| recuperacion | Búsqueda de fragmentos documentales. |
| seguridad_documental | Filtrado de documentos sospechosos. |
| armado_contexto | Construcción del contexto documental y sus referencias. |
| generacion | Duración observada de la llamada al modelo. |
| cadena_total | Duración completa de la cadena LangChain. |

La latencia de generación está incluida en la duración de la cadena completa. Estas dos mediciones no deben sumarse.

## 5. Validación mediante consultas reales

Fecha de validación: 18 de diciembre de 2026, hora de Chile. Los registros del contenedor muestran la fecha 19 de diciembre de 2026.

Se ejecutaron tres consultas controladas mediante FastAPI en Docker, utilizando Gemini real y ChromaDB sobre un corpus simulado.

| Indicador | Documental | Abstención | Inyección |
|---|---:|---:|---:|
| HTTP | 200 | 200 | 200 |
| Estado | respondida | sin_fuentes | bloqueada |
| Latencia total (ms) | 2948.78 | 2284.90 | 0.60 |
| Tokens de entrada | 1125 | 1062 | No aplica |
| Tokens de salida | 26 | 12 | No aplica |
| Tokens totales | 1151 | 1074 | No aplica |
| Tokens estimados de embeddings | 11 | 14 | No aplica |
| Costo generación estimado USD | 0.00032025 | 0.00028350 | No aplica |
| Costo embeddings estimado USD | 0.00000165 | 0.00000210 | No aplica |
| Fuentes | 1 | 0 | 0 |

Resultado: se generaron exactamente tres registros consolidados para tres consultas.

La consulta maliciosa fue bloqueada antes de la recuperación documental y de la llamada al modelo generativo.

## 6. Persistencia en Docker

El directorio `/app/logs` se encuentra asociado al volumen `projectpulse_logs`, independiente del volumen `projectpulse_chroma`.

Se verificó:

- Creación correcta del volumen.
- Disponibilidad del directorio.
- Permisos de escritura.
- Ejecución mediante usuario sin privilegios, UID 10001.
- Recreación del contenedor sin pérdida de registros.

Comando utilizado para recrear el contenedor:

`docker compose up -d --force-recreate --wait --wait-timeout 120`

Se compararon las huellas SHA-256 de ambos archivos antes y después de la recreación.

| Archivo | Resultado |
|---|---|
| logs_projectpulse.jsonl | SHA-256 idéntico |
| resumen_consultas.jsonl | SHA-256 idéntico |

Resultado obtenido:

`PASA: Los archivos de observabilidad permanecen intactos`

## 7. Pruebas automatizadas

Se incorporaron cinco pruebas específicas de observabilidad mediante componentes simulados, sin realizar llamadas reales al modelo:

1. Consulta exitosa.
2. Consulta bloqueada.
3. Consulta sin fuentes.
4. Error durante el procesamiento.
5. Medición de latencia ante error del modelo.

Resultado específico: 5 de 5 pruebas aprobadas.

Resultado de la suite completa: 230 pruebas aprobadas, cero fallos.

Se mantiene una advertencia de deprecación correspondiente al prototipo de agente desarrollado en etapas anteriores.

## 8. Validación end-to-end

Se ejecutó la matriz de escenarios mediante:

`python ejecutar_escenarios.py --dos-veces`

Resultados:

- 26 de 26 escenarios cumplidos.
- Segunda ejecución con los mismos resultados funcionales.
- Código de salida 0.
- Duración total de ambas ejecuciones: 42.068 segundos.

No se identificaron regresiones funcionales.

## 9. Privacidad y decisiones de diseño

Por decisión de diseño orientada a la privacidad, ProjectPulse no almacena el texto íntegro de las preguntas en los registros operativos. En su lugar, registra una huella SHA-256 truncada y la longitud de la consulta.

Esta decisión difiere del requerimiento literal de guardar la pregunta completa, pero permite mantener la correlación de eventos y reducir la exposición de información.

La huella no constituye un mecanismo de anonimización absoluta.

Los archivos operativos quedan excluidos del repositorio y de la imagen Docker.

## 10. Limitaciones

- Los costos corresponden a estimaciones basadas en las tarifas configuradas, no a facturación efectiva.
- El consumo de embeddings se estima mediante una aproximación de cuatro caracteres por token.
- Las etapas no ejecutadas o las métricas no disponibles se representan mediante campos ausentes o valores nulos, según corresponda.
- No se verificó el comportamiento bajo concurrencia elevada.
- El resumen se genera para las consultas procesadas por el servicio RAG, no para todas las peticiones HTTP rechazadas previamente por FastAPI.
- Se observaron episodios de latencia elevada, como V-02 con 9856.65 ms y E-17 con 5600.34 ms.
- La evaluación utiliza datos simulados, no información real de clientes.

## 11. Conclusión

ProjectPulse cuenta con un mecanismo de observabilidad funcional, probado y persistente, que permite seguir la ejecución de las consultas, identificar resultados, medir tiempos, estimar costos y comprobar el bloqueo temprano de instrucciones sospechosas.

La implementación satisface técnicamente los objetivos de observabilidad del R12, con la diferencia deliberada y documentada respecto del almacenamiento del texto íntegro de las preguntas.