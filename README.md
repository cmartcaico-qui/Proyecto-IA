# ProjectPulse

Asistente de gestión y seguimiento de programas educativos y proyectos B2U mediante inteligencia artificial generativa.

- **Autora:** Cecilia Martínez Caico
- **Programa:** Especialización en Desarrollo con IA Generativa — Accenture
- **Versión:** 0.1.0
- **Etapa:** Gate 3 — Proyecto integrado

## 1. Problema y propósito

La información necesaria para gestionar proyectos educativos se encuentra frecuentemente distribuida en actas, informes y registros de seguimiento.

ProjectPulse busca centralizar la consulta de esta información, facilitar la identificación de compromisos y responsables, detectar vencimientos y apoyar la toma de decisiones mediante respuestas respaldadas por evidencia documental.

La solución corresponde a un MVP académico desarrollado con datos ficticios, inspirado en necesidades reales de gestión de programas B2U.

## 2. Funcionalidades implementadas

- Consultas documentales en lenguaje natural mediante RAG.
- Respuestas respaldadas por fuentes documentales.
- Abstención ante ausencia de evidencia suficiente.
- Consulta de compromisos, responsables y fechas límite.
- Clasificación automática de alertas de vencimiento.
- Validación de entradas y manejo controlado de errores.
- Protección frente a patrones conocidos de prompt injection.
- Versionado y selección de prompts aprobados.
- Trazabilidad mediante logs estructurados.
- Registro de latencias por etapa, tokens y costos estimados de generación y embeddings.
- Observabilidad consolidada mediante un registro JSONL por consulta RAG.
- Persistencia de registros de observabilidad mediante un volumen Docker.
- Dashboard web de seguimiento de compromisos y alertas.
- Asistente documental integrado en una interfaz web.
- Búsqueda, filtros e indicadores dinámicos de compromisos.
- Despliegue local de frontend y backend mediante Docker Compose.
- Pruebas automatizadas y escenarios end-to-end.

## 3. Arquitectura

### Arquitectura de componentes

```mermaid
flowchart LR
    U[Usuario] --> F[Frontend HTML y JavaScript]
    F --> N[Nginx - puerto 8081]
    N --> A[FastAPI - puerto 8000]
    HTTP[Cliente HTTP] --> A

    subgraph Docker[Contenedor backend ProjectPulse]
        A --> R[Servicio RAG - LangChain]
        A --> C[Gestion de compromisos]
        R --> V[Retriever ChromaDB]
        R --> S[Seguridad y validacion de citas]
        R --> L[Observabilidad JSONL]
        C --> D[compromisos.json]
    end

    V <--> DB[(Volumen projectpulse_chroma)]
    L --> LOG[(Volumen projectpulse_logs)]
    R --> G[Gemini API]
    V --> G
```

### Flujo de procesamiento de una consulta

```mermaid
flowchart TD
    A[Usuario] --> UI[Frontend web]
    UI --> NGINX[Nginx]
    NGINX --> B[FastAPI]
    HTTP[Cliente HTTP] --> B
    B --> C[Validacion Pydantic]
    C --> D[Consultas documentales]
    C --> E[Gestion de compromisos]
    D --> F[Filtro de entrada]
    F --> G{Inyeccion detectada}
    G -->|Si| H[Respuesta controlada]
    G -->|No| I[Retriever ChromaDB]
    I --> J[Filtro documental]
    J --> K{Contexto seguro}
    K -->|No| H
    K -->|Si| L[Gemini]
    M[Prompt aprobado] --> L
    L --> N[Validacion de citas]
    N --> O[Respuesta y fuentes o abstencion]
    E --> P[compromisos.json]
    P --> Q[Clasificacion de vencimientos]
    Q --> R[Respuesta HTTP]
    O --> R
    H --> R
    R --> UI
```

La recuperación documental y la generación de respuestas utilizan Gemini y ChromaDB. La clasificación de vencimientos se realiza mediante reglas deterministas de Python.

### Justificación de las decisiones técnicas

- Cadenas LCEL: permiten encadenar ChatPromptTemplate, el modelo
  generativo y StrOutputParser de forma modular.
- RAG: permite responder utilizando evidencia de los documentos
  del programa, en lugar de depender exclusivamente del
  conocimiento general del modelo.
- Gemini Flash-Lite: seleccionado para equilibrar capacidad de
  generación, latencia y costo estimado en el MVP.
- Fragmentación de 350 caracteres con solapamiento de 50:
  busca conservar continuidad entre los fragmentos documentales.
- Recuperación k=6: configuración experimental seleccionada
  para el corpus piloto.
- Python determinista: utilizado para calcular vencimientos
  sin delegar reglas de negocio al modelo generativo.

La solución operativa utiliza cadenas LCEL y RAG como técnicas
principales. Los prototipos de agentes y supervisión humana
desarrollados anteriormente se conservan como antecedentes.

## 4. Tecnologías utilizadas

| Componente | Tecnología |
|---|---|
| Lenguaje | Python 3.13.16 |
| API REST | FastAPI |
| Servidor backend | Uvicorn |
| Frontend | HTML, Tailwind CSS y JavaScript |
| Servidor web y proxy inverso | Nginx |
| Prototipado visual | Google Stitch |
| Validación | Pydantic |
| Modelo generativo | gemini-3.1-flash-lite |
| Embeddings | gemini-embedding-001 |
| Framework RAG | LangChain |
| Base vectorial | ChromaDB |
| Fragmentación | 350 caracteres |
| Solapamiento | 50 caracteres |
| Recuperación | k=6 |
| Temperatura | 0 |
| Supervisión humana de prompts | LangGraph, prototipo local |
| Contenerización | Docker y Docker Compose |
| Pruebas | pytest y httpx2 |
| Control de versiones | Git y GitHub |

## 5. Estructura del repositorio

```text
Proyecto-IA/
├── frontend/
│   ├── index.html
│   ├── app.js
│   ├── nginx.conf
│   └── Dockerfile
├── servicio/
├── src/
│   ├── corpus_projectpulse/
│   ├── prompts/
│   ├── servicio_rag.py
│   ├── rag_indexer.py
│   ├── indexar_projectpulse.py
│   ├── prevencion_prompt_inyeccion.py
│   ├── logs_rag.py
│   └── metricas_consulta.py
├── datos/
├── tests/
│   └── parciales/
├── docs/
│   └── evidencias_gate3/
├── escenarios.py
├── ejecutar_escenarios.py
├── verificar_ejecucion.py
├── registrar_ejecucion.py
├── verificar_registro.py
├── Dockerfile
├── compose.yml
├── requirements.txt
├── requirements-docker.txt
├── .env.example
└── README.md
```

## 6. Instalación y ejecución con Docker

### Requisitos previos

- Git.
- Docker Desktop o Docker Engine con Docker Compose.
- Conexión a Internet.
- Una API key válida de Gemini.
- Puertos locales 8000 y 8081 disponibles.

### Paso 1. Clonar el repositorio

```bash
git clone https://github.com/cmartcaico-qui/Proyecto-IA.git
cd Proyecto-IA
```

### Paso 2. Configurar las credenciales

```bash
test -f .env || cp .env.example .env
```

Completar la variable GEMINI_API_KEY en el archivo .env con una credencial propia.

La credencial real no debe incorporarse al repositorio, al código ni a la documentación.

### Paso 3. Crear el volumen persistente

```bash
docker volume create projectpulse_chroma
```

El volumen externo projectpulse_chroma almacena el índice
vectorial de ChromaDB.

Docker Compose crea automáticamente un segundo volumen,
projectpulse_logs, destinado a conservar los archivos JSONL
de observabilidad.

### Paso 4. Construir las imágenes

```bash
docker compose config --quiet
docker compose build
```

### Paso 5. Inicializar el índice documental

```bash
docker compose run --rm --no-deps api python src/indexar_projectpulse.py
```

En un volumen vacío, el corpus piloto contiene tres documentos y genera diez fragmentos.

Las ejecuciones posteriores reutilizan los documentos existentes, sin duplicarlos.

### Paso 6. Iniciar ProjectPulse

```bash
docker compose up -d --wait --wait-timeout 120
```

### Paso 7. Verificar disponibilidad

```bash
docker compose ps
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/salud
curl http://127.0.0.1:8081/api/salud
```

Respuesta esperada:

```json
{"estado":"ok"}
```

### Paso 8. Acceder a ProjectPulse

Interfaz web de seguimiento y consultas documentales:

http://127.0.0.1:8081

El frontend se comunica con FastAPI mediante Nginx.
La credencial de Gemini permanece en el backend.

![Dashboard ProjectPulse](docs/evidencias_gate3/frontend/01_dashboard.png)

### Acceso directo a la API

Documentación interactiva Swagger:

http://127.0.0.1:8000/docs

Especificación OpenAPI:

http://127.0.0.1:8000/openapi.json

Los endpoints `/health` y `/salud` confirman la disponibilidad
de la API, pero no garantizan por sí solos el funcionamiento
de Gemini ni del RAG.

### Detener la aplicación

```bash
docker compose down
```

Los volúmenes conservan el índice documental y los registros
de observabilidad cuando se detiene o recrea el contenedor.

No utilizar `docker compose down -v` ni eliminar los volúmenes
si se desea conservar los datos.

## 7. Endpoints disponibles

| Método | Ruta | Funcionalidad |
|---|---|---|
| GET | `/health` | Disponibilidad de la API |
| GET | `/salud` | Disponibilidad de la API (alias de /health) |
| POST | `/consultas` | Consulta documental mediante RAG |
| GET | `/compromisos` | Listado de compromisos y vencimientos |
| GET | `/compromisos/{compromiso_id}` | Consulta individual |

### Ejemplo de consulta documental

```json
{
    "pregunta": "¿Cuál es el estado del informe de avance del programa de prueba?"
}
```

Ejemplo de respuesta obtenida durante las validaciones:

```json
{
    "respuesta": "El informe de avance del programa ha sido entregado por el equipo académico el 27 de noviembre de 2026 [1].",
    "fuentes": ["informe_avance_01.txt"]
}
```

La redacción generada puede variar entre ejecuciones.

### Gestión de compromisos

```text
GET /compromisos?fecha_referencia=2026-12-02
```

La fecha de referencia es opcional. Si no se proporciona, se utiliza la fecha actual del servidor.

### Clasificación de alertas

| Alerta | Condición |
|---|---|
| completado | Compromiso completado |
| sin_plazo | Compromiso pendiente sin fecha límite |
| vencido | Fecha límite superada |
| vence_hoy | Fecha límite igual a la fecha de referencia |
| por_vencer | Entre 1 y 7 días restantes |
| en_plazo | Más de 7 días restantes |

## 8. Seguridad y gobernanza

La prevención de prompt injection implementa tres capas:

1. Separación de roles system y human.
2. Delimitación explícita del contexto documental y la pregunta.
3. Detección de patrones sospechosos antes de llamar al LLM.

ProjectPulse incorpora:

- Filtrado de preguntas y documentos con patrones sospechosos.
- Bloqueo temprano de inyecciones detectadas en las preguntas.
- Validación de referencias documentales.
- Abstención cuando no existe evidencia suficiente.
- Selección de la última versión aprobada del prompt.
- Credenciales mediante variables de entorno.
- Contenedor ejecutado con usuario sin privilegios.
- Publicación de la API restringida a localhost.
- Registro de incidentes mediante identificadores de seguimiento y huellas.

Estos controles reducen los riesgos evaluados, pero no garantizan una protección universal frente a ataques ni constituyen una certificación de seguridad.

### Observabilidad

ProjectPulse registra eventos técnicos y resúmenes consolidados
en dos archivos JSONL:

- `logs_projectpulse.jsonl`
- `resumen_consultas.jsonl`

Cada resumen incluye fecha, trace ID, huella de la pregunta,
latencia total, latencias por etapa, tokens, costos estimados,
cantidad de fuentes y estado del procesamiento.

Los estados registrados son respondida, sin_fuentes,
bloqueada y error.

Los archivos se almacenan en `/app/logs` dentro del contenedor,
asociado al volumen persistente projectpulse_logs.

Consultar los últimos registros:

```bash
docker compose exec api tail -n 3 /app/logs/resumen_consultas.jsonl
```

Por privacidad, no se almacena el texto íntegro de las preguntas.
La huella utilizada reduce la exposición de información, pero
no constituye anonimización absoluta.

## 9. Pruebas y verificación

Para ejecutar las pruebas desde Windows con Git Bash, preparar un entorno virtual independiente del contenedor:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
```

Con la API activa en Docker:

```bash
PYTHONPATH=src python -m pytest -q --import-mode=importlib
```

Ejecutar los escenarios end-to-end:

```bash
python ejecutar_escenarios.py --dos-veces
```

### Últimos resultados verificados

Validaciones iniciales: 18 de diciembre de 2026.

Regresión tras incorporar el frontend: 19 de diciembre de 2026.

| Indicador | Resultado |
|---|---|
| Pruebas automatizadas | 232/232 |
| Escenarios end-to-end | 26/26 |
| Categorías de escenarios | 11 |
| Repetibilidad de escenarios | Confirmada en dos corridas |
| Pruebas de inyección directa automatizadas | 9/9 |
| Variantes adicionales de inyección validadas mediante API | 5/5 |
| Pruebas específicas de observabilidad | 5/5 |
| Consultas reales de observabilidad | 3/3 |
| Persistencia de archivos JSONL | 2/2 |
| Corpus documental | 3 documentos, 10 fragmentos |
| Indexación repetida sin duplicación | Validada |
| Endpoints de disponibilidad | 2/2 |
| Auditoría de secretos | 0 coincidencias en 468 objetos Git revisados |
| Disponibilidad del backend en Docker | Healthy |
| Frontend Docker y comunicación con API | Validado |
| Pruebas funcionales manuales del frontend | 6 de 6 verificadas |

Se mantiene una advertencia de obsolescencia de RunnableWithMessageHistory de LangChain, sin fallos en las pruebas evaluadas.

Los resultados corresponden a las ejecuciones realizadas y al corpus ficticio utilizado.

## 10. Documentación y evidencias

### Diseño del proyecto

- [Ficha de diseño funcional](docs/ficha_diseno_funcional.md)
- [Decisiones de arquitectura](docs/decision-arquitectura.md)
- [Diagrama de arquitectura](docs/diagrama_arquitectura.png)
- [Límites de autonomía](docs/limites_autonomia_projectpulse.md)

### Calidad y ejecución

- [Pruebas parciales](docs/pruebas_parciales.md)
- [Bitácora de ajustes](docs/bitacora_ajustes.md)
- [Registro de ejecución](docs/registro_ejecucion.md)
- [Validación de seguridad](docs/evidencias_gate3/validacion_seguridad.md)
- [Registro de contenerización](docs/evidencias_gate3/docker/registro_contenerizacion.md)
- [Documentación de endpoints](docs/endpoints.md)
- [Prueba de transferencia](docs/evidencias_gate3/docker/registro_transferencia.md)
- [Validación de recuperación R6](docs/evidencias_gate3/validacion_recuperacion.md)
- [Validación de secretos R10](docs/evidencias_gate3/validacion_secretos.md)
- [Validación de observabilidad R12](docs/evidencias_gate3/validacion_observabilidad.md)
- [Validación del frontend](docs/evidencias_gate3/validacion_frontend.md)
- [Matriz de cumplimiento R1–R13](docs/evidencias_gate3/matriz_cumplimiento.md)

### Evolución del proyecto

- [Historial de desarrollo y evidencias de Gates 1 y 2](docs/historial_desarrollo.md)

Las evidencias históricas conservan los resultados y configuraciones de sus respectivas etapas.

## 11. Limitaciones actuales

- Corpus documental ficticio de tamaño reducido.
- Dependencia de la disponibilidad de Gemini e Internet.
- Protección contra inyección basada en patrones conocidos.
- Validación de referencias sin verificación semántica completa de todas las afirmaciones.
- Persistencia documental basada en nombres de archivos.
- Gestión de compromisos mediante datos simulados.
- Interfaz web de consulta y seguimiento, sin edición de compromisos.
- Validación manual del frontend en Chrome, sin pruebas automatizadas de navegador.
- Dependencia de recursos visuales externos de Tailwind CSS y fuentes.
- Sin autenticación de usuarios ni exposición pública.
- Notificaciones automáticas aún no implementadas.
- Sin integración operativa con Google Workspace o Slack.
- Variabilidad de latencia en llamadas a servicios externos.
- Costos registrados mediante estimaciones y no facturación efectiva.
- Registro de huellas de preguntas en lugar del contenido íntegro,
  como decisión de privacidad respecto del requisito R12.
- Sin evaluación exhaustiva de usuarios concurrentes ni grandes volúmenes.
- Auditoría de secretos limitada a los patrones y referencias examinados.

ProjectPulse no modifica sistemas externos ni ejecuta acciones operativas autónomas.

## 12. Evolución futura

- Integración controlada con fuentes documentales autorizadas.
- Seguimiento de múltiples programas educativos.
- Ampliación de semáforos y checklists para múltiples proyectos.
- Generación asistida de informes de avance.
- Notificaciones de compromisos y vencimientos.
- Integración con Google Workspace y Slack.
- Supervisión humana antes de ejecutar acciones externas.

## 13. Alcance académico

ProjectPulse es un MVP académico orientado a demostrar la integración de inteligencia artificial generativa, recuperación documental, servicios HTTP, seguridad, trazabilidad, pruebas y despliegue controlado.

Su implementación en entornos operativos reales requerirá evaluaciones adicionales de calidad, privacidad, seguridad y gobernanza.
