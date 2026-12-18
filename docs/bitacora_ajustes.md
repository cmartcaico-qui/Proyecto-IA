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

## 3. Iteraciones de ajuste

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
|---|---|---|---|---|---|---|
| 1 | Registro de consumo del RAG | configuración | Incorporar src/registro_rag.py al Dockerfile | 19 de 19 | 19 de 19 | conservar |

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

## 10. Limitaciones respecto de la actividad de Learning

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

## 11. Verificación final de la ejecución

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

## 12. Conclusiones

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
