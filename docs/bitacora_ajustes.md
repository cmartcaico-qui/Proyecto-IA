# Bitácora de ajustes - ProjectPulse

## 1. Línea base

Fecha: 18 de diciembre de 2026.

- Entorno: Docker Compose.
- Modelo: gemini-3.1-flash-lite.
- Datos: corpus documental simulado.
- Pruebas automatizadas: 213 de 213.
- Tiempo de pruebas automatizadas: 24,26 segundos.
- Escenarios end-to-end: 19 de 19.
- Categorías: 10.
- Duración inicial: 20,637 segundos.
- Repetibilidad funcional: confirmada.
- Duración de dos corridas: 39,560 segundos.
- Código de salida: 0.

## 2. Clasificación de hallazgos

| ID | Hallazgo | Clasificación | Evidencia |
|---|---|---|---|
| PP-EJE-01 | Error en el registro de consumo del RAG | Configuración de contenerización | 24 errores ModuleNotFoundError en tres corridas |
| PP-EJE-03 | Cobertura limitada del detector y delimitación del contexto insuficientemente explícita | Seguridad y prompt | Nuevas variantes de inyección y requerimiento R5 |
| PP-EJE-04 | Ausencia de resumen consolidado por consulta y persistencia independiente de logs | Observabilidad y configuración | Revisión de registros JSONL y requerimiento R12 |

## 3. Iteraciones de ajuste

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
|---|---|---|---|---|---|---|
| 1 | Registro de consumo del RAG | configuración | Incorporar src/registro_rag.py al Dockerfile | 19 de 19 | 19 de 19 | conservar |
| 2 | Cobertura limitada de seguridad del RAG | prompt | Delimitar contexto y ampliar patrones de detección de inyección | 26 de 26 | 26 de 26 | conservar |
| 3 | Observabilidad sin consolidación ni persistencia independiente | configuración | Incorporar métricas por consulta, resumen JSONL y volumen Docker para logs | 26 de 26 | 26 de 26 | conservar |

## 4. Evidencia de la iteración 1

### Diagnóstico

El callback HandlerDeTrazabilidad.on_llm_end generaba
un ModuleNotFoundError al intentar importar calcular_costo
desde registro_rag.py.

El módulo no estaba incluido en la imagen Docker.

### RED

La importación aislada dentro del contenedor falló.

- ModuleNotFoundError.
- Código de salida: 1.

### Ajuste

Se incorporó únicamente src/registro_rag.py al bloque COPY
del Dockerfile.

No se modificaron los prompts, el RAG, las dependencias
ni el corpus documental.

### GREEN

- Importación de calcular_costo: correcta.
- Código de salida: 0.
- Contenedor: healthy.

### Regresión funcional

- Escenarios cumplidos: 19 de 19.
- Duración: 21,229 segundos.
- Código de salida: 0.
- Errores del callback detectados: 0.

### Evidencia de trazabilidad

- Eventos consumo_llm: 8 de 8.
- Tokens de entrada: 8798.
- Tokens de salida: 135.
- Tokens totales: 8933.
- Costo estimado de generación: USD 0.002402.

### Decisión

Conservar el ajuste.

La corrección recupera la trazabilidad del consumo del modelo
sin introducir regresiones funcionales.

No representa un aumento en la cantidad de escenarios
end-to-end cumplidos.

## 5. Observaciones técnicas

- RunnableWithMessageHistory presenta una advertencia de
  obsolescencia. Su migración queda fuera del alcance
  de esta iteración.
- La evaluación se realiza mediante la API.
- La repetibilidad corresponde a los criterios funcionales
  evaluados y no a la igualdad textual de las respuestas.

## 6. Ampliación de la cobertura end-to-end

Se fortalecieron las expectativas de V-02 y V-05
y se incorporó E-20, que requiere integrar información
procedente de dos documentos.

Resultados de la nueva línea base:

- Escenarios cumplidos: 20 de 20.
- Categorías: 10.
- Repetibilidad funcional: confirmada.
- Duración de dos corridas: 162,281 segundos.
- Código de salida: 0.

## 7. Hallazgo PP-EJE-02: variabilidad de rendimiento

Durante la primera corrida ampliada se observaron
dos consultas con latencias superiores al objetivo:

- E-14: 51,738 segundos.
- E-19: 57,231 segundos.
- Consultas inferiores a 15 segundos: 7 de 9.
- Cumplimiento de rendimiento en esta muestra: 77,78%.

El análisis de trazabilidad permitió localizar la mayor
parte de la demora entre los eventos retriever_end
y llm_end.

En la segunda corrida, ambas consultas presentaron
intervalos aproximados de 2 segundos entre esos eventos.

La configuración predeterminada del modelo contempla:

- max_retries: 6.
- timeout: None.

No se pudo confirmar que los reintentos fueran la causa
de las demoras.

### Decisión técnica:

Mantener la configuración actual del modelo y registrar
el riesgo de variabilidad de rendimiento.

No se modifica el código sin evidencia suficiente.

Este hallazgo queda pendiente de una evaluación específica
de rendimiento y no constituye una iteración de ajuste
ejecutada.

## 8. Ampliación definitiva de escenarios

Se incorporaron seis escenarios adicionales:

- E-21 a E-25: valores límite de la clasificación
  de compromisos.
- E-26: validación de una fecha de referencia inexistente.

No fue necesario modificar el código productivo.

## 9. Resultados finales de la evaluación end-to-end

- Escenarios definidos: 26.
- Identificadores únicos: 26.
- Categorías: 11.
- Primera corrida: 26 de 26.
- Segunda corrida: 26 de 26.
- Repetibilidad funcional: confirmada.
- Duración de ambas corridas: 32,179 segundos.
- Código de salida: 0.
- Consultas RAG inferiores a 15 segundos en la
  primera corrida: 9 de 9.

## 10. Limitaciones de la evaluación inicial de Learning

Se realizó una iteración de ajuste productivo,
correspondiente a la recuperación de la trazabilidad
del consumo de Gemini dentro del contenedor.

La ampliación de escenarios permitió aumentar la
cobertura sin identificar nuevos defectos funcionales
que justificaran modificar el código.

Por lo tanto, quedan pendientes los siguientes requisitos
específicos del criterio EJE-2:

- Segunda iteración de ajuste productivo.
- Mejora cuantitativa de escenarios cumplidos.

No se introdujeron defectos artificiales para justificar
ajustes ni se modificaron los criterios para simular
mejoras inexistentes.

## 11. Verificación histórica de la ejecución

Fecha: 18 de diciembre de 2026.

| Criterio | Resultado | Evidencia |
|---|---|---|
| EJE-1 | PASA | 26 escenarios en 11 categorías |
| EJE-2 | FALLA | Una iteración de las dos requeridas |
| EJE-3 | PASA | API disponible y saludable |
| EJE-4 | PASA | 26 de 26 escenarios cumplidos |
| EJE-5 | FALLA | Resultados repetibles, pero la última iteración conservada registra 19 de 19 y la cobertura actual es de 26 de 26 |

- Comprobaciones cumplidas: 3 de 5.
- Duración: 68,937 segundos.
- Código de salida: 1.

## 12. Conclusiones de la evaluación inicial

ProjectPulse supera todos los escenarios funcionales
definidos y demuestra repetibilidad respecto de los
criterios evaluados.

Se corrigió un defecto real de contenerización que
impedía registrar el consumo de tokens y los costos
estimados de generación.

La cobertura de evaluación se amplió de 19 a 26
escenarios, sin introducir regresiones funcionales.

Se mantiene documentado el riesgo de variabilidad
en la latencia del modelo.

El ejercicio genérico permitió completar la metodología
de ajuste iterativo exigida por Learning.

En ProjectPulse se conservan los criterios originales
del verificador y se reconocen los incumplimientos
de EJE-2 y EJE-5, sin alterar las evidencias históricas
ni simular mejoras inexistentes.

La evaluación se realiza desde la API, sin una
interfaz de usuario independiente.

## 13. Evidencia de la iteración 2 — Seguridad del RAG

### Diagnóstico

La implementación inicial detectaba patrones conocidos de inyección directa e indirecta. Sin embargo, era necesario ampliar la cobertura de detección y delimitar explícitamente el contexto documental y la pregunta.

### Ajuste

- Incorporación de delimitadores explícitos en el prompt.
- Ampliación de patrones sospechosos.
- Incorporación de pruebas de separación de roles, delimitación y consultas legítimas.
- Conservación del bloqueo previo a la recuperación y generación.

### Resultados

| Indicador | Antes | Después |
|---|---:|---:|
| Pruebas automatizadas aprobadas | 217 | 225 |
| Pruebas de inyección directa | 4 | 9 |
| Escenarios end-to-end cumplidos | 26/26 | 26/26 |

Se verificaron cinco variantes adicionales de inyección mediante la API real, obteniendo cinco bloqueos correctos.

Las consultas legítimas continuaron funcionando.

Commit: d5d585f.

### Decisión

Conservar la mejora de seguridad, sin modificar los criterios de aceptación originales.

Evidencia: [Validación de seguridad R5](evidencias_gate3/validacion_seguridad.md).

## 14. Evidencia de la iteración 3 — Observabilidad

### Diagnóstico

El sistema registraba eventos técnicos, tokens y costos, pero no consolidaba las métricas en un único registro por consulta.

Adicionalmente, los registros almacenados dentro del contenedor podían perderse al recrearlo.

### Ajuste

- Incorporación del módulo metricas_consulta.
- Medición de latencias por etapa.
- Registro consolidado de estados, tokens y costos.
- Creación de resumen_consultas.jsonl.
- Configuración del volumen persistente projectpulse_logs.
- Exclusión de registros operativos del repositorio y de la imagen Docker.

### Resultados

| Indicador | Antes | Después |
|---|---:|---:|
| Pruebas automatizadas aprobadas | 225 | 230 |
| Pruebas específicas de observabilidad | 0 | 5 |
| Escenarios end-to-end cumplidos | 26/26 | 26/26 |

Se verificaron tres consultas reales y se generaron exactamente tres resúmenes.

Se recreó el contenedor y se comprobó que los dos archivos JSONL conservaron su contenido mediante comparación SHA-256.

Commit: 0e697fc.

### Decisión

Conservar el ajuste porque mejora la capacidad de diagnóstico, seguimiento y auditoría sin introducir regresiones funcionales.

Evidencia: [Validación de observabilidad R12](evidencias_gate3/validacion_observabilidad.md).

## 15. Validaciones complementarias

Se incorporó el endpoint /salud como alias de /health, conservando la compatibilidad con Docker y los clientes existentes.

Resultados:

- 232 pruebas automatizadas aprobadas.
- Dos pruebas de disponibilidad aprobadas.
- Ambos endpoints disponibles en Docker.
- Cinco rutas funcionales documentadas en OpenAPI.
- Indexación repetida sin duplicación.
- Recuperación semántica de seis fragmentos.

Commit: 825d2ce.

## 16. Consideraciones sobre el ajuste iterativo

Las nuevas iteraciones amplían la seguridad, observabilidad y cobertura de pruebas del sistema.

La cantidad de escenarios funcionales aprobados permanece en 26 de 26 antes y después de los ajustes. Por consiguiente, las mejoras no representan un aumento en esa métrica específica.

Se conservan los resultados históricos de la evaluación anterior y no se alteran los criterios del verificador para simular mejoras inexistentes.

## 17. Verificación actualizada de la ejecución

Fecha: 18 de diciembre de 2026.

| Criterio | Resultado | Evidencia |
|---|---|---|
| EJE-1 | PASA | 26 escenarios en 11 categorías |
| EJE-2 | FALLA | Ninguna iteración aumentó la cantidad de escenarios aprobados |
| EJE-3 | PASA | La API responde correctamente |
| EJE-4 | PASA | 26 de 26 escenarios cumplidos |
| EJE-5 | PASA | Dos corridas iguales y coherentes con la bitácora |

- Comprobaciones cumplidas: 4 de 5.
- Duración: 68,887 segundos.
- Código de salida: 1.

La evaluación mejoró de 3 a 4 comprobaciones cumplidas.

El criterio EJE-2 permanece pendiente porque las mejoras
implementadas fortalecieron la seguridad, observabilidad
y cobertura de pruebas, sin aumentar la cantidad de
escenarios funcionales aprobados.

Se conservan los criterios originales del verificador.