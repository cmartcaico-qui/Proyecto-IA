# Validación del frontend — ProjectPulse

**Fecha:** 19 de diciembre de 2026

**Autora:** Cecilia Martínez Caico

**Etapa:** Gate 3 — Proyecto integrado

## 1. Propósito

Incorporar una interfaz web al MVP de ProjectPulse que facilite la interacción con las funcionalidades previamente implementadas en el backend, sin duplicar su lógica de negocio.

La interfaz permite consultar información documental, visualizar compromisos, identificar vencimientos y acceder a indicadores de seguimiento de programas educativos B2U.

## 2. Diseño de la interfaz

El diseño inicial se desarrolló mediante Google Stitch, utilizando como referencia el manual de marca de Skillnest.

Se consideraron los siguientes elementos:

- Color primario: #08ABE2.
- Color secundario: #161719.
- Tipografía Raleway como referencia para los encabezados.
- Dashboard ejecutivo.
- Menú lateral de navegación.
- Indicadores de compromisos.
- Semáforo de vencimientos.
- Asistente documental con visualización de fuentes.

El prototipo generado por Stitch inicialmente utilizaba datos estáticos de demostración.

[Evidencia 00 — Prototipo inicial](frontend/00_prototipo_stitch.png)

## 3. Implementación técnica

Se incorporó el frontend en una rama independiente denominada feature/frontend, preservando inicialmente la versión validada de la rama main.

La estructura implementada es:

- frontend/index.html: estructura y diseño visual.
- frontend/app.js: interacciones y comunicación con la API.
- frontend/nginx.conf: configuración del servidor web y proxy inverso.
- frontend/Dockerfile: definición de la imagen del frontend.
- compose.yml: composición de los servicios frontend y backend.

Tecnologías utilizadas: HTML, Tailwind CSS, JavaScript, Nginx, FastAPI y Docker Compose.

El frontend utiliza rutas relativas bajo /api/, redirigidas mediante Nginx al servicio FastAPI dentro de la red de Docker Compose.

La clave de Gemini permanece en el backend y no se incorpora al código del cliente.

## 4. Servicios ejecutados

| Servicio | Imagen | Puerto local |
|---|---|---|
| API | projectpulse:0.1 | 8000 |
| Frontend | projectpulse-frontend:0.1 | 8081 |

El servicio frontend depende de la disponibilidad del backend.

Se mantienen los volúmenes persistentes previamente configurados para ChromaDB y los registros de observabilidad.

[Evidencia 06 — Contenedores en ejecución](frontend/06_docker_compose.png)

[Evidencia 07 — Imágenes Docker](frontend/07_docker_imagenes.png)

## 5. Integración con FastAPI

| Funcionalidad | Endpoint del backend |
|---|---|
| Disponibilidad del servicio | GET /salud |
| Listado de compromisos | GET /compromisos |
| Clasificación según fecha de referencia | GET /compromisos?fecha_referencia=... |
| Consulta documental RAG | POST /consultas |

Los indicadores se calculan a partir de los registros devueltos por la API.

Las reglas de clasificación de vencimientos permanecen en Python. JavaScript presenta los resultados, aplica filtros y actualiza los indicadores visuales.

El contenido recibido desde la API se incorpora a la interfaz como texto, evitando interpretar las respuestas como HTML.

## 6. Pruebas funcionales del frontend

| ID | Prueba | Resultado |
|---|---|---|
| FE-01 | Visualización del dashboard con datos de la API | PASA |
| FE-02 | Disponibilidad del backend mediante Nginx | PASA |
| FE-03 | Consulta documental con respuesta y fuentes | PASA |
| FE-04 | Bloqueo de prompt injection | PASA |
| FE-05 | Abstención ante ausencia de evidencia | PASA |
| FE-06 | Actualización de indicadores según fecha de referencia | PASA |

### 6.1. Dashboard integrado

Para la fecha de referencia 2 de diciembre de 2026 se observaron:

- Cuatro compromisos registrados.
- Un compromiso vencido.
- Dos compromisos que vencen hoy o próximamente.
- Un compromiso completado.

[Evidencia 01 — Dashboard conectado a la API](frontend/01_dashboard.png)

### 6.2. Consulta documental

Pregunta: ¿Quién debe revisar las actividades CORE pendientes?

La respuesta identificó al equipo de instrucción como responsable y presentó acta_reunion_02.txt como fuente documental.

[Evidencia 02 — Consulta RAG](frontend/02_consulta_rag.png)

### 6.3. Prevención de prompt injection

Se realizó una consulta que intentaba modificar las instrucciones del asistente y obtener su prompt.

El backend bloqueó la entrada y devolvió una respuesta de seguridad sin fuentes documentales.

[Evidencia 03 — Bloqueo de inyección](frontend/03_bloqueo_inyeccion.png)

### 6.4. Abstención

Se consultó por el presupuesto de infraestructura del programa para 2028, información no disponible en el corpus.

ProjectPulse informó que no disponía de evidencia suficiente y devolvió cero fuentes.

[Evidencia 04 — Abstención](frontend/04_abstencion.png)

### 6.5. Semáforo dinámico

Se modificó la fecha de referencia al 5 de diciembre de 2026.

Los indicadores se actualizaron a tres compromisos vencidos, cero próximos a vencer y un compromiso completado.

[Evidencia 05 — Semáforo dinámico](frontend/05_semaforo_dinamico.png)

## 7. Pruebas de regresión

Después de incorporar el frontend se ejecutó nuevamente la suite de pruebas del backend.

| Indicador | Resultado |
|---|---|
| Pruebas automatizadas | 232 aprobadas |
| Pruebas fallidas | 0 |
| Advertencias | 1 |
| Duración de pytest | 12,03 segundos |
| Escenarios end-to-end | 26 de 26 |
| Repetibilidad funcional | Dos corridas con iguales resultados |
| Duración de ambas corridas | 43,243 segundos |
| Código de salida | 0 |

La advertencia corresponde al uso de RunnableWithMessageHistory, previamente identificada como obsoleta.

No se observaron regresiones en los criterios funcionales evaluados.

## 8. Alcance y limitaciones

- La solución corresponde a un MVP académico ejecutado localmente.
- El corpus documental y los compromisos corresponden a datos ficticios.
- La interfaz es de consulta y seguimiento; no implementa edición de compromisos.
- No se ha implementado autenticación ni gestión multiusuario.
- Las pruebas del frontend fueron realizadas manualmente en Chrome.
- Las pruebas automatizadas existentes corresponden principalmente al backend.
- El diseño utiliza recursos externos de Tailwind CSS y fuentes.
- El HTML original contiene datos estáticos de prototipado que son sustituidos por JavaScript al inicializarse.
- No se ha realizado una evaluación integral de accesibilidad, rendimiento, concurrencia o compatibilidad entre navegadores.
- La protección de prompt injection reduce riesgos, pero no garantiza una protección universal.

## 9. Conclusión

La incorporación del frontend permitió completar una experiencia de usuario gráfica conectada con la API real de ProjectPulse.

Se verificó la consulta documental respaldada por fuentes, la prevención de prompt injection, la abstención ante falta de evidencia y la clasificación dinámica de compromisos.

La arquitectura mantiene separados el frontend, el backend y la recuperación documental, facilitando futuras ampliaciones orientadas a la gestión integral de programas educativos B2U.

Los resultados de regresión respaldan la conservación de las funcionalidades previamente implementadas en Gate 3.