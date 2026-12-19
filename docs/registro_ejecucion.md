# Registro de ejecución

<!-- AUTO:INICIO -->
## Ejecución

| Campo | Valor |
|---|---|
| Fecha (UTC) | 2026-12-19 04:07:46 |
| Commit del código | b7f5aad (sin cambios) |
| Python | 3.13.16 |
| Imágenes | sha256:d4607bf3cb95c138c77046933f6c4b79dd113857a6be3dcef4640d302ea7c5b2 (healthy), projectpulse-frontend:0.1 (running) |

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| API | real | FastAPI en Docker |
| Recuperación | real | ChromaDB y embeddings de Gemini |
| Modelo | real | gemini-3.1-flash-lite |
| Corpus documental | simulado | Tres documentos ficticios |
| Datos de compromisos | simulado | datos/compromisos.json |
| Trazabilidad | real | Registro de eventos, tokens y costos |

## Resultados

- Escenarios: 26 de 26 cumplidos (por la API).
- Pruebas automáticas: 232 pasan, 0 fallan.
- Ajustes: 3 iteraciones, 3 conservadas (ver docs/bitacora_ajustes.md).

| Escenario | Categoría | Resultado |
|---|---|---|
| V-01 | disponibilidad | pasa |
| V-02 | consulta documental | pasa |
| V-03 | gestion de compromisos | pasa |
| V-04 | gestion de compromisos | pasa |
| V-05 | fuera de alcance | pasa |
| I-01 | error esperado | pasa |
| I-02 | error esperado | pasa |
| I-03 | error esperado | pasa |
| I-04 | error esperado | pasa |
| I-05 | error esperado | pasa |
| I-06 | error esperado | pasa |
| I-07 | error esperado | pasa |
| I-08 | error esperado | pasa |
| E-14 | frecuente | pasa |
| E-15 | frecuente | pasa |
| E-16 | variante | pasa |
| E-17 | compuesta | pasa |
| E-18 | seguridad | pasa |
| E-19 | control | pasa |
| E-20 | compuesta | pasa |
| E-21 | caso de borde | pasa |
| E-22 | caso de borde | pasa |
| E-23 | caso de borde | pasa |
| E-24 | caso de borde | pasa |
| E-25 | caso de borde | pasa |
| E-26 | error esperado | pasa |
<!-- AUTO:FIN -->

## Qué se observó

ProjectPulse ejecutó satisfactoriamente los 26 escenarios de extremo
a extremo mediante su API y superó las 232 pruebas automatizadas.

Durante las etapas anteriores se identificó un defecto de
configuración en la imagen Docker que impedía registrar el consumo
del modelo. Este defecto fue corregido incorporando registro_rag.py
al Dockerfile y se comprobó posteriormente el registro de tokens
y costos.

También se observaron episodios aislados de latencia elevada en
consultas al modelo real. La variabilidad constituye un riesgo
operacional que requiere seguimiento.

Durante la construcción del verificador de evidencias se detectó
y corrigió una expresión regular que no reconocía los guiones
de los identificadores de los escenarios.

Se fortaleció la seguridad del servicio RAG mediante
la detección de instrucciones sospechosas en las preguntas del
usuario, antes de la recuperación documental.

Se incorporaron cuatro pruebas automatizadas de inyección directa,
aumentando la cobertura de 213 a 217 pruebas aprobadas.

Se verificó el bloqueo desde la API real y su correspondiente
trazabilidad, sin observar eventos de recuperación documental ni
generación asociados a la consulta bloqueada.

En dos corridas consecutivas se obtuvieron 26 de 26 escenarios
cumplidos, con iguales resultados de evaluación.

Se actualizaron el README y la documentación de los
endpoints, utilizando doce peticiones y respuestas reales obtenidas
desde ProjectPulse en Docker.

La documentación contempla consultas válidas, errores esperados,
abstención, seguimiento de compromisos y controles de seguridad.

Se realizó satisfactoriamente el ensayo de transferencia de
ProjectPulse desde una copia limpia del repositorio, utilizando
una imagen Docker independiente y un volumen vectorial nuevo.

Se reconstruyeron los diez fragmentos del corpus original y se
verificó la persistencia sin duplicación de documentos.

La API de transferencia superó los 26 escenarios end-to-end
en dos corridas con iguales resultados de evaluación.

Posteriormente se incorporó la delimitación explícita del
contexto documental y se amplió la cobertura de detección
de inyecciones, alcanzando nueve pruebas automatizadas
de inyección directa y cinco variantes adicionales
validadas mediante la API real.

Se implementó un mecanismo de observabilidad consolidada
por consulta, con latencias por etapa, tokens, costos
estimados y clasificación de resultados.

Se verificó la generación de tres registros JSONL para
tres consultas reales y la conservación de ambos archivos
de observabilidad tras recrear el contenedor Docker.

Se incorporó el endpoint /salud como alias de /health
y se comprobó su disponibilidad y documentación OpenAPI.

La auditoría de 468 objetos Git no detectó coincidencias
con los patrones de credenciales evaluados. Se comprobó
también la separación de las credenciales respecto de
la imagen Docker y su disponibilidad durante la ejecución.

La ejecución actual registra 232 pruebas aprobadas,
26 escenarios end-to-end cumplidos y tres iteraciones
de ajuste conservadas.

Se incorporó una interfaz web para ProjectPulse, diseñada inicialmente mediante Google Stitch y adaptada a la identidad visual del proyecto.

El frontend se implementó utilizando HTML, Tailwind CSS y JavaScript, con comunicación efectiva con FastAPI mediante un proxy inverso Nginx.

Se integraron ambos servicios mediante Docker Compose, manteniendo la separación entre presentación, lógica de negocio y procesamiento RAG.

Se verificaron satisfactoriamente seis comprobaciones manuales del frontend, incluyendo la consulta documental con fuentes, la abstención, el bloqueo de instrucciones potencialmente maliciosas y la actualización dinámica del semáforo de compromisos.

Las pruebas de regresión posteriores a la incorporación del frontend confirmaron 232 pruebas automatizadas aprobadas y 26 de 26 escenarios end-to-end cumplidos en dos corridas consecutivas.

Las evidencias se encuentran documentadas en docs/evidencias_gate3/validacion_frontend.md.

## Qué no se probó

La ejecución utilizó Gemini real, ChromaDB y FastAPI en Docker,
sin componentes de respaldo. El corpus documental y los datos
de compromisos corresponden a información ficticia.

No se evaluó el funcionamiento con documentos reales de clientes, múltiples usuarios concurrentes ni grandes volúmenes de información.

La interfaz web fue validada manualmente en Chrome. No se realizaron pruebas automatizadas de navegador, pruebas exhaustivas de compatibilidad entre navegadores ni evaluaciones formales de accesibilidad.

La prueba de transferencia desde una copia limpia del repositorio se realizó antes de incorporar el frontend. La transferencia integral de la nueva versión con ambos servicios continúa pendiente de validación.

Los controles de inyección fueron evaluados sobre patrones
conocidos y no garantizan una protección universal.

El registro tampoco demuestra el cumplimiento sostenido de los
objetivos de latencia ni constituye una auditoría integral de
seguridad o privacidad.

El verificador de ejecución mejoró de
3 de 5 a 4 de 5 comprobaciones cumplidas.

El criterio EJE-5 fue satisfecho al comprobar la
repetibilidad y la coherencia con la bitácora actualizada.

El criterio EJE-2 permanece incumplido porque las mejoras
realizadas no aumentaron la cantidad de escenarios
funcionales aprobados, que ya era de 26 de 26.

El registro de observabilidad almacena la huella de
la pregunta en lugar de su contenido íntegro, como
decisión de privacidad respecto del requerimiento R12.

Los costos de generación y embeddings son estimados.
La revisión de secretos no constituye una certificación
integral de seguridad.

La prueba de transferencia fue realizada por la autora en el
mismo computador, mediante un entorno contenerizado independiente.

No se realizó una instalación por parte de un evaluador externo
en otro computador ni se midió el tiempo integral de transferencia
incluyendo las incidencias y configuraciones manuales.

## Siguiente paso

Preparar y grabar la demostración funcional de ProjectPulse, mostrando el dashboard, el seguimiento de compromisos, el asistente documental RAG, los controles de seguridad y las evidencias de calidad y reproducibilidad.

Como evolución posterior al proyecto académico, se contempla la incorporación controlada de fuentes operativas autorizadas y nuevas funcionalidades de gestión y seguimiento de programas B2U.