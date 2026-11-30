# Decisión de personalización: ProjectPulse

## 1. El problema

ProjectPulse es un asistente inteligente orientado al seguimiento
y control de proyectos, diseñado para identificar compromisos,
responsables, fechas, pendientes y riesgos a partir de actas,
informes y registros de seguimiento.

La información utilizada cambia frecuentemente, por lo que
el sistema necesita consultar documentación actualizada,
manteniendo la trazabilidad de las fuentes y evitando generar
afirmaciones sin respaldo documental.

Durante el Gate 2 se implementó un pipeline RAG funcional
sobre un corpus piloto ficticio, como base para la futura
generación de alertas, semáforos, checklists e informes de avance.

## 2. Resultado del método de decisión

Apliqué las cinco preguntas del método de decisión a la situación actual de ProjectPulse.

- **RAG: 5 puntos.**
- **PEFT: 1 punto.**
- **Fine-tuning completo: 0 puntos.**

La técnica mejor puntuada fue **RAG**, sin empate.

### Justificación de las cinco respuestas

1. **Información que cambia frecuentemente: True.** Revisé documentación del Liceo Vate Vicente Huidobro correspondiente a septiembre, octubre y noviembre de 2026. En septiembre, el acta de seguimiento del 08/09 registra acuerdos sobre certificación, preparación de estudiantes y coordinación de Elevatech. En octubre, el acta del 06/10 incorpora nuevos antecedentes de estudiantes y confirma actividades del proceso de certificación. En noviembre, se generaron y actualizaron documentos de cierre y certificación. Esto evidencia que el conjunto de información que ProjectPulse necesita consultar incorpora antecedentes nuevos mensualmente, aunque no significa que cada archivo individual se modifique todos los meses.
**Fuentes revisadas (documentación interna de referencia):**

- Acta de seguimiento LVVH – 08/09/2026.
- Acta de seguimiento LVVH – 06/10/2026.
- Listado de estudiantes para certificación – noviembre 2026.

Por razones de privacidad y confidencialidad, no se publican
los enlaces ni el contenido de estos documentos internos.

La documentación operativa real fue utilizada únicamente
como referencia para justificar la elección de RAG.
El corpus implementado durante el Gate 2 es ficticio.

2. **Problemas de formato o tono: False.** Realicé una evaluación de **20 respuestas reales de Gemini (`gemini-3.1-flash-lite`)**, utilizando situaciones ficticias de seguimiento de proyectos: 7 consultas de extracción de compromisos, 7 de detección de alertas y 6 de generación de estados. Las 20 respuestas cumplieron la estructura JSON esperada, sin errores de formato (**0 de 20; 0 %**). Adicionalmente, la revisión manual no identificó incumplimientos del tono profesional, la claridad o la consistencia de redacción. Por lo tanto, no se alcanza el umbral de 3 incumplimientos en 20 respuestas (15 %) establecido en la actividad. Los resultados están registrados en `evaluacion_formato_projectpulse.jsonl`. Se observaron oportunidades de mejora en la interpretación de la gravedad de ciertos riesgos, que corresponden a precisión del contenido y no a errores de estructura.

3. **Dataset grande y de calidad: False.** Actualmente tengo 10 ejemplos etiquetados de ProjectPulse en `dataset_tuning.py`, distribuidos entre compromisos, pendientes y alertas. No alcanzo los 200 ejemplos utilizados como referencia en el ejercicio.

4. **Presupuesto limitado o iteración rápida: True.** Establezco como requisito de ProjectPulse poder incorporar cambios documentales y comprobar sus efectos en menos de un día, sin realizar nuevos entrenamientos del modelo. Es un objetivo de diseño, no una medición de rendimiento ya realizada.

5. **Múltiples variantes del modelo: False.** Actualmente ProjectPulse contempla un único comportamiento general de seguimiento, sin requerir dos o más variantes entrenadas para distintos clientes o productos.

### Análisis de sensibilidad

Al cambiar únicamente `informacion_cambia_seguido` de True a False, RAG disminuye de 5 a 2 puntos, mientras PEFT mantiene 1 punto y fine-tuning completo 0 puntos.

RAG continúa siendo la técnica mejor puntuada. Esto permite comprobar que la elección no depende exclusivamente del criterio de actualización mensual, sino también de la necesidad de incorporar cambios rápidamente sin entrenar nuevamente el modelo.

## 3. Técnica elegida y justificación

Se selecciona RAG como estrategia principal de personalización
para ProjectPulse.

La decisión se fundamenta en:

- La actualización frecuente de actas, informes y compromisos.
- La necesidad de identificar las fuentes documentales.
- La posibilidad de incorporar nuevos documentos sin entrenar
  nuevamente el modelo.
- La necesidad de realizar iteraciones rápidas.
- La disponibilidad limitada de ejemplos etiquetados para
  entrenamiento personalizado.

El fine-tuning completo no se prioriza porque requiere preparar
un conjunto de entrenamiento y disponer de recursos adicionales.
Además, no resuelve directamente la necesidad de consultar
información documental actualizada.

PEFT se considera una alternativa futura para especializar
el comportamiento del modelo, particularmente si se detectan
problemas recurrentes de formato, tono o clasificación.

Sin embargo, la evaluación de 20 respuestas realizada previamente
no identificó errores de formato ni incumplimientos de tono
que justifiquen priorizar esta técnica.

RAG permite actualizar el conocimiento documental de ProjectPulse
sin modificar los parámetros del modelo generativo.

La personalización del comportamiento se complementa mediante
prompts especializados, versionados y aprobados por supervisión
humana.

## 4. Implementación realizada durante el Gate 2

Se implementó un pipeline RAG funcional utilizando:

- Modelo generativo: gemini-3.1-flash-lite.
- Modelo de embeddings: gemini-embedding-001.
- Base vectorial persistente: Chroma.
- Corpus piloto: tres documentos ficticios.
- Total de fragmentos: 10.
- Chunk size: 350 caracteres.
- Chunk overlap: 50 caracteres.
- Recuperación: k=5.
- Prompt activo: V3.
- Supervisión humana: LangGraph.

El pipeline permite indexar documentos, recuperar fragmentos,
filtrar instrucciones sospechosas y generar respuestas con citas.

También se comprobó la actualización incremental del índice,
evitando duplicar documentos previamente indexados.

La integración con documentación operativa real de Skillnest
se mantiene como una etapa futura, sujeta a revisión de
privacidad, permisos y seguridad de la información.

## 5. Evidencia experimental del Gate 2

Se evaluaron cuatro configuraciones de recuperación mediante
siete consultas con evidencia documental identificada manualmente.

| Configuración | Precisión | Recall | F1 |
|---|---:|---:|---:|
| k=3 | 0.429 | 0.664 | 0.465 |
| k=5 | 0.429 | 0.900 | 0.529 |
| k=7 | 0.327 | 0.936 | 0.448 |
| k=10 | 0.257 | 1.000 | 0.384 |

Se seleccionó k=5 por presentar el mayor F1 promedio entre
las configuraciones evaluadas.

Adicionalmente, se evaluaron ocho respuestas generadas por
ProjectPulse utilizando el prompt V3 aprobado.

Resultados:

- Corrección factual: 8 de 8.
- Completitud: 8 de 8.
- Cobertura de citas: 7 de 7.
- Respaldo de citas a nivel documental: 7 de 7.
- Abstención correcta ante ausencia de información: 1 de 1.

La revisión documental fue asistida por IA y corresponde
exclusivamente a las respuestas de la ejecución evaluada.

Estos resultados respaldan la viabilidad de RAG para el caso
de uso, aunque no garantizan el mismo desempeño sobre corpus
de mayor tamaño o documentación operativa real.

Archivos de evidencia:

- resultados_recuperacion_projectpulse.json
- resultados_respuestas_revisadas_projectpulse.json
- decision_recuperacion_projectpulse.md
- evaluacion_formato_projectpulse.jsonl
- prompts/registro_versiones.json

## 6. Conclusión y evolución futura

RAG se mantiene como la estrategia principal de personalización
de ProjectPulse debido a la naturaleza dinámica de la información,
la necesidad de trazabilidad documental y los resultados obtenidos
durante el Gate 2.

No se requiere implementar fine-tuning completo ni PEFT en esta
etapa del proyecto.

En el futuro, estas técnicas podrán reevaluarse si se dispone
de un conjunto de entrenamiento de calidad y se identifican
limitaciones recurrentes del comportamiento del modelo que no
puedan resolverse mediante prompts o mejoras del pipeline RAG.

RAG y PEFT no son estrategias excluyentes y podrían combinarse
si la evolución del proyecto lo justifica.