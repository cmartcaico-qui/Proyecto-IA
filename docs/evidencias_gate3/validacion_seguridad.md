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