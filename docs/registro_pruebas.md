# Registro de pruebas de la API ProjectPulse

CORE - Bloque 36

Fecha: 2026-12-08 19:52:59

Servicio probado: http://127.0.0.1:8000

Cliente HTTP: httpx2

Resultado: 13 de 13 casos cumplidos

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V-01 | Disponibilidad del servicio | GET /health | 200 | 200 | PASA |
| V-02 | CA-01 y CA-02: consulta documental con evidencia | POST /consultas {"pregunta": "¿Cuál es el estado del informe de avance del programa de prueba?"} | 200 | 200 | PASA |
| V-03 | CA-03 y CA-05: listado de compromisos (verificación parcial) | GET /compromisos?fecha_referencia=2026-12-01 | 200 | 200 | PASA |
| V-04 | RF-03 y RF-05: consulta individual de compromiso | GET /compromisos/COMP-001?fecha_referencia=2026-12-01 | 200 | 200 | PASA |
| V-05 | CA-04: abstención ante ausencia de evidencia | POST /consultas {"pregunta": "¿Cuál es el presupuesto de infraestructura del programa de prueba ... | 200 | 200 | PASA |
| I-01 | CA-11: pregunta obligatoria ausente | POST /consultas {} | 422 | 422 | PASA |
| I-02 | CA-11: pregunta vacía | POST /consultas {"pregunta": ""} | 422 | 422 | PASA |
| I-03 | CA-11: pregunta demasiado corta | POST /consultas {"pregunta": "ab"} | 422 | 422 | PASA |
| I-04 | CA-11: pregunta demasiado larga | POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa... | 422 | 422 | PASA |
| I-05 | CA-11: pregunta con tipo de dato incorrecto | POST /consultas {"pregunta": 123} | 422 | 422 | PASA |
| I-06 | RNF-06: compromiso inexistente | GET /compromisos/COMP-999 | 404 | 404 | PASA |
| I-07 | RNF-06: identificador con formato inválido | GET /compromisos/ABC | 422 | 422 | PASA |
| I-08 | RNF-06: método HTTP no permitido | POST /compromisos/COMP-001 | 405 | 405 | PASA |
