# Registro de contenerización — ProjectPulse

## 1. Identificación

- Proyecto: ProjectPulse.
- Autora: Cecilia Martínez Caico.
- Fecha: 17 de diciembre de 2026.
- Etapa: Gate 3.
- Versión de la aplicación: 0.1.0.
- Imagen Docker: projectpulse:0.1.
- Estado: Contenerización implementada y validada.

## 2. Objetivo

Garantizar que ProjectPulse pueda ejecutarse en un entorno
contenerizado, reproducible e independiente del entorno virtual
local de Windows, conservando las funcionalidades desarrolladas
durante los Gates 1 y 2.

La implementación considera la integración de FastAPI, el servicio
RAG, Gemini, ChromaDB, la gestión de compromisos y los mecanismos
de validación existentes.

## 3. Componentes de la solución

| Componente | Tecnología o configuración |
|---|---|
| Lenguaje | Python 3.13.16 |
| API | FastAPI 0.165.0 |
| Servidor | Uvicorn |
| Orquestación RAG | LangChain |
| Modelo generativo | gemini-3.1-flash-lite |
| Modelo de embeddings | gemini-embedding-001 |
| Base vectorial | ChromaDB 1.5.9 |
| Imagen base | python:3.13.16-slim |
| Contenerización | Docker |
| Composición | Docker Compose |
| Usuario del contenedor | app, UID 10001 |
| Puerto publicado | 127.0.0.1:8000 |
| Volumen persistente | projectpulse_chroma |
| Colección vectorial | langchain |

## 4. Archivos incorporados

| Archivo | Propósito |
|---|---|
| Dockerfile | Define la construcción y ejecución de la imagen. |
| .dockerignore | Excluye credenciales y archivos innecesarios. |
| requirements-docker.txt | Define las dependencias directas y sus versiones. |
| compose.yml | Centraliza la configuración del servicio. |

No fue necesario modificar la lógica original del RAG para
realizar la contenerización.

## 5. Arquitectura contenerizada

El usuario realiza consultas a través de la API publicada
localmente en el puerto 8000.

FastAPI valida las solicitudes y ejecuta el servicio RAG,
que recupera información documental desde ChromaDB y utiliza
Gemini para generar respuestas fundamentadas.

ChromaDB se ejecuta de manera integrada en la aplicación
y utiliza un volumen externo administrado por Docker.

### Flujo de ejecución

Cliente externo
    -> FastAPI
    -> Validación de entrada
    -> Servicio RAG
    -> Embeddings de la consulta
    -> Retriever de ChromaDB
    -> Filtrado de contenido potencialmente malicioso
    -> Prompt aprobado
    -> Gemini
    -> Validación de respuesta y fuentes
    -> Respuesta HTTP

## 6. Gestión de seguridad

Se implementaron y verificaron las siguientes medidas:

- Exclusión del archivo .env mediante .gitignore.
- Exclusión del archivo .env mediante .dockerignore.
- Inyección de credenciales durante la ejecución.
- Ausencia del archivo .env dentro de la imagen.
- Ejecución mediante un usuario sin privilegios de administrador.
- Publicación de la API restringida a localhost.
- Conservación de los mecanismos de validación del RAG.
- Validación silenciosa de Docker Compose para evitar
  mostrar las credenciales.

### Resultados de las comprobaciones

| Comprobación | Resultado |
|---|---|
| Archivo .env excluido de Git | Correcto |
| Archivo .env excluido de Docker | Correcto |
| Archivo .env dentro de la imagen | No existe |
| GEMINI_API_KEY disponible en ejecución | True |
| UID del usuario del contenedor | 10001 |
| Acceso publicado en localhost | Correcto |

La inyección mediante variables de entorno evita incorporar
la credencial a la imagen, pero no constituye un sistema
especializado de gestión de secretos.

Los usuarios con acceso administrativo a Docker pueden
inspeccionar la configuración del contenedor.

## 7. Persistencia de ChromaDB

Se creó un volumen externo denominado projectpulse_chroma.

El volumen se conecta al directorio interno:

    /app/src/vectorstore_projectpulse

Se realizaron pruebas de escritura y recuperación de un
archivo temporal mediante dos contenedores independientes.

El primer contenedor escribió el archivo y fue eliminado.
El segundo contenedor recuperó correctamente su contenido.

Posteriormente se eliminó el archivo temporal y se ejecutó
el indexador original de ProjectPulse.

### Resultados de indexación

| Indicador | Primera ejecución | Segunda ejecución |
|---|---:|---:|
| Chunks existentes al iniciar | 0 | 10 |
| Documentos nuevos | 3 | 0 |
| Total de chunks | 10 | 10 |

### Documentos indexados

- acta_reunion_01.txt
- acta_reunion_02.txt
- informe_avance_01.txt

La segunda ejecución comprobó la persistencia del índice
y la ausencia de duplicación de fragmentos para documentos
previamente indexados.

La base vectorial original de Windows se mantuvo independiente
del volumen Docker.

## 8. Configuración de Docker Compose

Se configuró un servicio denominado api dentro del proyecto
projectpulse.

Características:

- Imagen: projectpulse:0.1.
- Construcción mediante el Dockerfile existente.
- Credencial GEMINI_API_KEY obligatoria.
- Puerto publicado: 127.0.0.1:8000:8000.
- Volumen externo: projectpulse_chroma.
- HEALTHCHECK heredado del Dockerfile.

Se validó la configuración mediante:

    docker compose config --quiet

Resultado: código de salida 0.

La aplicación se inició mediante:

    docker compose up -d --build

Resultado: construcción exitosa y creación de la red
projectpulse_default y del contenedor projectpulse-api-1.

## 9. Pruebas de funcionamiento

### 9.1. Disponibilidad de la API

Endpoint:

    GET /health

Resultado:

    HTTP 200 OK
    {"estado": "ok"}

Estado final del contenedor: healthy.

El endpoint /health verifica la disponibilidad de la API,
pero no comprueba por sí solo la disponibilidad de Gemini
ni el funcionamiento completo del RAG.

### 9.2. Consulta real al RAG

Endpoint:

    POST /consultas

Pregunta:

    ¿Cuál es el plazo para validar la nómina de estudiantes?

Respuesta obtenida:

    El plazo para validar la nómina de estudiantes habilitados
    para certificación es el 30 de noviembre de 2026 [1], [2].

Fuentes:

- informe_avance_01.txt
- acta_reunion_01.txt

Resultado: HTTP 200 OK.

### 9.3. Pruebas automatizadas de integración

Comando utilizado:

    python -m pytest tests/test_integracion_projectpulse.py -v

| Prueba | Resultado |
|---|---|
| test_consulta_real_con_fuentes | PASSED |
| test_compromisos_reales | PASSED |
| test_abstencion_real | PASSED |
| test_alertas_reales | PASSED |

Resultado final con Docker Compose:

- Pruebas ejecutadas: 4.
- Pruebas aprobadas: 4.
- Pruebas fallidas: 0.
- Tasa de aprobación: 100%.
- Tiempo total: 6,95 segundos.

### 9.4. Comparación de entornos

| Entorno | Pruebas aprobadas | Tiempo total |
|---|---:|---:|
| Windows local | 4/4 | 23,19 s |
| Docker manual | 4/4 | 5,90 s |
| Docker Compose | 4/4 | 6,95 s |

Los resultados corresponden a ejecuciones individuales.

No es posible atribuir las diferencias de tiempo exclusivamente
a Docker, debido a la variabilidad de las respuestas de Gemini
y a las condiciones de ejecución.

### 9.5. Verificación del índice después de Compose

Se verificó directamente la colección de ChromaDB desde
el contenedor administrado por Docker Compose.

Resultado:

    [('langchain', 10)]

Esto confirma que el índice persistente se encuentra
disponible sin necesidad de regenerar los embeddings.

## 10. Registro de incidencias

### INC-DOCKER-001: Error de interpretación del cuerpo HTTP

Problema:
Una consulta enviada mediante curl con caracteres especiales
produjo HTTP 400 Bad Request.

Mensaje:

    There was an error parsing the body

Clasificación:
Problema de envío o codificación de la solicitud desde
el entorno de ejecución.

Pruebas realizadas:

1. Consulta con caracteres especiales mediante curl:
   HTTP 400.
2. Consulta sin caracteres especiales mediante curl:
   HTTP 200.
3. Consulta con caracteres Unicode mediante Python requests:
   HTTP 200.

Solución:
Utilizar una serialización JSON adecuada mediante Python
requests para enviar correctamente los caracteres Unicode.

La evidencia apunta a un problema de codificación o
construcción de la petición original, aunque no se
inspeccionaron los bytes enviados por curl.

Estado: resuelto mediante una alternativa de envío validada.

No fue necesario modificar el código de la aplicación.

## 11. Decisiones arquitectónicas

### DEC-DOCKER-001: ChromaDB integrado

Se decidió mantener ChromaDB integrado en el servicio API,
evitando incorporar un servidor de base de datos independiente.

Justificación:
Conservar la arquitectura existente y reducir la complejidad
operativa del MVP.

### DEC-DOCKER-002: Volumen externo

Se decidió utilizar un volumen externo administrado por Docker.

Justificación:
Conservar el índice vectorial al eliminar o recrear
los contenedores y evitar regeneraciones innecesarias
de embeddings.

### DEC-DOCKER-003: Credenciales en tiempo de ejecución

Se decidió proporcionar la clave de Gemini mediante variables
de entorno, sin incorporarla al Dockerfile ni a la imagen.

Justificación:
Reducir el riesgo de exposición de credenciales en imágenes
o repositorios.

### DEC-DOCKER-004: Acceso local

Se decidió restringir la publicación del puerto 8000
a la dirección 127.0.0.1.

Justificación:
El MVP se encuentra en una etapa de desarrollo y validación
local, sin requerimientos de exposición pública.

### DEC-DOCKER-005: Servicio API único

Se decidió implementar inicialmente un único servicio
en Docker Compose, sin incorporar un frontend adicional.

Justificación:
Priorizar los requerimientos funcionales indispensables
y conservar el alcance definido para el proyecto.

Swagger permite consultar y probar los endpoints disponibles.

## 12. Limitaciones identificadas

| Limitación | Impacto | Tratamiento |
|---|---|---|
| Volumen externo requerido | Una instalación nueva necesita crear el volumen. | Documentar la inicialización. |
| Indexación por nombre de fuente | No detecta automáticamente cambios en documentos ya indexados. | Mejora futura del indexador. |
| Dependencia de Gemini | Requiere conectividad, credenciales y disponibilidad del proveedor. | Documentar y evaluar escenarios de error. |
| Credenciales como variables de entorno | Pueden ser inspeccionadas por administradores de Docker. | Restringir accesos al entorno. |
| HEALTHCHECK básico | No valida el RAG completo. | Complementar con pruebas de integración. |
| Logs dentro del contenedor | Pueden perderse al eliminar el contenedor. | Evaluar persistencia de registros. |
| Dependencias transitivas | No todas se encuentran fijadas explícitamente. | Mejorar la reproducibilidad futura. |
| Sin frontend propio | La interacción se realiza mediante API, clientes HTTP o Swagger. | Evaluar según alcance y necesidades. |

## 13. Instrucciones preliminares para una instalación nueva

Desde la raíz del proyecto, disponer de un archivo .env
con GEMINI_API_KEY configurada.

Crear el volumen:

    docker volume create projectpulse_chroma

Construir la imagen:

    docker compose build

Inicializar el índice vectorial:

    docker compose run --rm --no-deps api python src/indexar_projectpulse.py

Iniciar la aplicación:

    docker compose up -d

Verificar los servicios:

    docker compose ps

Comprobar la API:

    curl -i http://localhost:8000/health

Acceder a Swagger:

    http://localhost:8000/docs

Estas instrucciones deberán verificarse posteriormente
mediante una instalación desde cero y documentarse
en el README definitivo.

## 14. Evidencias visuales

### Evidencia 1. Docker Desktop

![ProjectPulse ejecutándose en Docker](01_projectpulse_docker.png)

### Evidencia 2. Documentación Swagger

![Endpoints de ProjectPulse](02_projectpulse_swagger.png)

### Evidencia 3. Pruebas de integración

![Pruebas de integración aprobadas](03_projectpulse_integracion.png)

## 15. Conclusiones

ProjectPulse fue contenerizado exitosamente mediante Docker
y Docker Compose, integrando los componentes desarrollados
durante las etapas anteriores del proyecto.

Se verificaron la gestión de credenciales, la persistencia
del almacenamiento vectorial, la idempotencia de la indexación
para documentos existentes y el funcionamiento de la API.

Las cuatro pruebas automatizadas de integración fueron
aprobadas en el entorno contenerizado.

La solución cuenta con una base funcional para continuar
con las actividades de integración extremo a extremo,
aseguramiento de calidad, seguridad, documentación
y defensa correspondientes al Gate 3.

La contenerización se considera implementada y validada
para los escenarios evaluados, sin que ello implique
la aprobación automática de todos los requisitos del Gate 3.
