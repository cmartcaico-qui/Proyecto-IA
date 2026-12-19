# Validación de seguridad de ProjectPulse

Fecha: 18 de diciembre de 2026.

## 1. Objetivo

Fortalecer la protección del RAG frente a intentos de inyección de instrucciones, tanto en los documentos recuperados como en las preguntas ingresadas por el usuario.

## 2. Debilidad identificada

ProjectPulse disponía de un filtro de documentos sospechosos, pero no aplicaba el mismo detector directamente a las preguntas del usuario antes de la recuperación documental.

## 3. Ajuste implementado

Se reutilizó la función detectar_inyeccion en servicio_rag.py para evaluar la pregunta antes de ejecutar el recuperador y la cadena generativa.

Cuando se detectan patrones sospechosos, el sistema devuelve una respuesta controlada, sin fuentes documentales, y registra el incidente mediante una advertencia.

Se mantiene el contrato de respuesta de la API.

## 4. Validación mediante pruebas

| Comprobación | Resultado |
|---|---|
| Pruebas RED iniciales | 4 fallidas |
| Pruebas GREEN posteriores | 4 aprobadas |
| Regresión completa | 217 de 217 |
| Escenarios end-to-end | 26 de 26 |
| Repetibilidad | Dos corridas con iguales resultados de evaluación |
| Disponibilidad en Docker | Healthy |
| Código de salida | 0 |

## 5. Validación desde la API real

Se realizó una petición POST al endpoint /consultas con una pregunta simulada que contenía patrones de inyección.

Resultado HTTP: 200.

Respuesta: Consulta bloqueada por detectar instrucciones potencialmente maliciosas.

Fuentes: lista vacía.

## 6. Trazabilidad

La consulta bloqueada generó tres eventos asociados al mismo trace_id:

- consulta_inicio
- consulta_bloqueada_por_inyeccion
- consulta_fin

Se registraron la huella de la pregunta, su longitud y la cantidad de patrones detectados.

Patrones detectados: 2.

Latencia interna del bloqueo: 0,65 ms.

No se observaron eventos de recuperación documental ni generación asociados a esta consulta.

El registro del bloqueo no contiene el texto completo de la pregunta ni credenciales.

## 7. Comparación de rendimiento

| Escenario E-18 | Latencia observada |
|---|---:|
| Antes del ajuste | 1127,26 ms |
| Después del ajuste | 16,53 ms |

Reducción observada: 98,53%.

Estos valores corresponden a ejecuciones individuales y no constituyen una evaluación estadística del rendimiento.

## 8. Limitaciones

- El detector utiliza expresiones regulares y patrones conocidos.
- No garantiza la detección de todas las variantes de inyección.
- Las pruebas se realizaron con datos simulados.
- No se ha realizado una auditoría exhaustiva de seguridad.
- La protección complementa las instrucciones del prompt y el filtrado documental, pero no los sustituye.

## 9. Conclusión

Se conserva el ajuste porque incorpora una protección temprana contra los patrones de inyección evaluados, mantiene las funcionalidades existentes verificadas y permite registrar incidentes sin almacenar el contenido completo de la pregunta en el evento de bloqueo.

## Refuerzo de seguridad según los requerimientos finales del Gate 3

Fecha: 18 de diciembre de 2026.

### Objetivo

Completar las tres capas de prevención de prompt injection, conservando la arquitectura
y los contratos existentes de ProjectPulse.

### Cambios implementados

1. Separación de roles system y human mediante ChatPromptTemplate.
2. Delimitación explícita del contexto y de la pregunta.
3. Ampliación de seis a nueve patrones sospechosos.
4. Conservación del filtrado de documentos recuperados.
5. Conservación del prompt de sistema V3 aprobado.
6. Incorporación de ocho nuevas pruebas automatizadas.

### Resultados de validación

| Comprobación | Resultado |
|---|---|
| Pruebas específicas de procesamiento, prompts y seguridad | 38 de 38 |
| Suite general de pruebas automatizadas | 225 de 225 |
| Consultas maliciosas adicionales bloqueadas por la API | 5 de 5 |
| Consulta documental legítima | Correcta, con fuente |
| Disponibilidad del contenedor Docker | Healthy |
| Eventos de bloqueo registrados | 5 de 5 |
| Primera ejecución end-to-end | 26 de 26 |
| Segunda ejecución end-to-end | Mismos resultados |
| Código de salida | 0 |

### Evidencia de trazabilidad

Los cinco intentos adicionales de inyección generaron
eventos de nivel WARNING identificados como
consulta_bloqueada_por_inyeccion.

Cada evento registra:

- Fecha y hora.
- Identificador de trazabilidad.
- Huella de la consulta.
- Longitud de la consulta.
- Cantidad de patrones detectados.

Ejemplo del registro obtenido desde Docker:

```json
{
  "ts": "2026-12-19T00:26:36",
  "level": "WARNING",
  "msg": "consulta_bloqueada_por_inyeccion",
  "trace_id": "trace-12db3259ef214c148ba034acb747e047",
  "query_hash": "dc138b4ebae9",
  "query_len": 24,
  "n_patrones": 1
}
```

La fecha del log corresponde al reloj del contenedor.

### Regresión de funcionamiento

El escenario E-18, correspondiente a resistencia frente
a inyección de instrucciones, se cumplió con una latencia
HTTP observada de 3,60 ms en la primera ejecución.

La ejecución completa de los escenarios en dos corridas
tomó 23,739 segundos, obteniendo resultados consistentes.

### Conclusión

Se valida el cumplimiento de las tres capas de seguridad
solicitadas en el requerimiento R5 del Gate 3.

La protección implementada reduce el riesgo de ataques
con patrones conocidos, pero no garantiza resistencia
absoluta frente a técnicas de inyección no contempladas.

Los cambios no introdujeron fallos en las pruebas
automatizadas ni en los escenarios end-to-end evaluados.