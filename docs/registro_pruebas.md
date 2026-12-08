# Registro de pruebas de la API ProjectPulse

CORE - Bloque 36

Fecha: 2026-12-08 19:36:52

Servicio probado: http://127.0.0.1:8000

Cliente HTTP: httpx2

Resultado: 12 de 12 casos cumplidos

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V01 | Disponibilidad del servicio | GET /health | 200 | 200 | PASA |
| V02 | CA-01 y CA-02: consulta documental con evidencia | POST /consultas {"pregunta": "¿Cuál es el estado del informe de avance del programa de prueba?"} | 200 | 200 | PASA |
| V03 | CA-03 y CA-05: listado de compromisos (verificación parcial) | GET /compromisos?fecha_referencia=2026-12-01 | 200 | 200 | PASA |
| V04 | RF-03 y RF-05: consulta individual de compromiso | GET /compromisos/COMP-001?fecha_referencia=2026-12-01 | 200 | 200 | PASA |
| I01 | CA-11: pregunta obligatoria ausente | POST /consultas {} | 422 | 422 | PASA |
| I02 | CA-11: pregunta vacía | POST /consultas {"pregunta": ""} | 422 | 422 | PASA |
| I03 | CA-11: pregunta demasiado corta | POST /consultas {"pregunta": "ab"} | 422 | 422 | PASA |
| I04 | CA-11: pregunta demasiado larga | POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa... | 422 | 422 | PASA |
| I05 | CA-11: pregunta con tipo de dato incorrecto | POST /consultas {"pregunta": 123} | 422 | 422 | PASA |
| I06 | RNF-06: compromiso inexistente | GET /compromisos/COMP-999 | 404 | 404 | PASA |
| I07 | RNF-06: identificador con formato inválido | GET /compromisos/ABC | 422 | 422 | PASA |
| I08 | RNF-06: método HTTP no permitido | POST /compromisos/COMP-001 | 405 | 405 | PASA |
