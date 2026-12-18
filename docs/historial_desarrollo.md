# Plantilla de repositorio base — Especialización en Desarrollo con IA Generativa (Accenture)

Esta es la estructura base que vas a usar como punto de partida para tu proyecto en este programa. Es la misma estructura que vas a ir ampliando bloque a bloque, hasta llegar a la aplicación completa que entregas en el Gate 3.

## Cómo empezar

Estos pasos se completan de forma progresiva a lo largo de la Unidad U1.2, no todos el mismo día:

1. Descarga este archivo comprimido (adjunto en la plataforma) y descomprímelo en tu computador. Inicializa el control de versiones sobre esa carpeta y registra tu primer commit con esta estructura base, tal como llegó, antes de modificar nada.
2. Crea tu entorno virtual de Python (por ejemplo, con `venv`) y actívalo.
3. Instala las dependencias que necesites y regístralas en `requirements.txt` (al inicio puede estar vacío o con muy pocas).
4. Copia `.env.example` a un archivo nuevo llamado `.env`, y completa ahí tus credenciales reales (llaves de API, tokens). El archivo `.env` nunca se sube al repositorio: ya está excluido en `.gitignore`.

## Estructura de carpetas

- `src/` : todo el código fuente de tu proyecto va aquí.
- `docs/` : documentación técnica del proyecto (diagramas, decisiones de arquitectura, notas).
- `tests/` : pruebas de tu código (las vas a usar más adelante en el programa, cuando el proyecto lo requiera).
- `requirements.txt` : dependencias de Python de tu proyecto, para que cualquier otra persona pueda reconstruir tu entorno con un solo comando.
- `.env.example` : plantilla de las variables de entorno que tu proyecto necesita, sin valores reales. Tu archivo `.env` real (con tus credenciales) nunca se commitea.
- `.gitignore` : le dice a Git qué archivos y carpetas ignorar (entre ellos, tu entorno virtual y tu archivo `.env`).

## Reglas que se mantienen durante todo el programa

- Ningún secreto (contraseña, llave de API, token) va escrito directamente en el código ni en ningún archivo que se suba al repositorio.
- Cada proyecto nuevo tiene su propio entorno virtual: no se comparten dependencias entre proyectos distintos.
- Todo el trabajo que se entrega en este programa vive en un repositorio de GitHub, sin excepción.

# ProjectPulse — Miniaplicación de seguimiento de proyectos con IA Generativa
ProjectPulse es una miniaplicación desarrollada durante la Especialización en Desarrollo con IA Generativa. Su objetivo es analizar información de seguimiento de proyectos e identificar compromisos, alertas, pendientes y estado general utilizando la API de Gemini.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/cmartcaico-qui/Proyecto-IA.git
cd Proyecto-IA
```
### 2. Crear y activar un entorno virtual

En Windows con Git Bash:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar la API key de Gemini

Copia el archivo de ejemplo:

```bash
test -f .env || cp .env.example .env
```

Luego abre `.env` y reemplaza:

```text
GEMINI_API_KEY=tu_llave_aqui
```

por tu API key real de Gemini.

La clave real no debe subirse al repositorio.

### 5. Ejecutar ProjectPulse

Desde la raíz del proyecto:

```bash
cd src
python consumir_gemini.py
```

### 6. Validar la consistencia del banco de prompts

Desde la carpeta `src`:

```bash
python consistencia.py
```

Los resultados se guardan en:

```text
src/prompts/registro_resultados.json
```

## Registro del ensayo de instalación limpia

Durante la preparación del Gate 1 se detectó que `python-dotenv` estaba instalado localmente, pero no estaba incluido inicialmente en `requirements.txt`.

También se detectó que `.env.example` utilizaba `API_KEY`, mientras que el código esperaba `GEMINI_API_KEY`.

Ambos puntos fueron corregidos antes de repetir el ensayo de instalación limpia.

- Fecha: 23/10/2026.
- Se clonó el repositorio en una carpeta nueva.
- Se creó un entorno virtual desde cero.
- Se instalaron las dependencias únicamente desde `requirements.txt`.
- Se configuró `.env` a partir de `.env.example`.
- Se ejecutó `src/consumir_gemini.py` correctamente contra la API real de Gemini.
- Se ejecutó `src/consistencia.py` correctamente, obteniendo 3/3 respuestas válidas en los tres prompts del banco.
- `git status` confirmó que `.env` no está siendo versionado.
- Durante la preparación se corrigió la ausencia de `python-dotenv` en `requirements.txt` y se ajustó `.env.example` para usar `GEMINI_API_KEY`.

Resultado final: el proyecto puede instalarse y ejecutarse desde cero siguiendo únicamente las instrucciones del repositorio.

## Documentación técnica de ProjectPulse

El desarrollo de ProjectPulse contempla documentación técnica que permite registrar las decisiones de arquitectura, los criterios de evaluación del modelo y los límites de autonomía de los agentes de inteligencia artificial.

### Documentos disponibles

- [Decisiones de arquitectura](./decision-arquitectura.md): definición de la arquitectura y decisiones técnicas del proyecto.
- [Límites de evaluación y métricas](./limites_metrica.md): criterios utilizados para evaluar los resultados del procesamiento de información.
- [Límites de autonomía de ProjectPulse](./limites_autonomia_projectpulse.md): clasificación de riesgos, supervisión humana, revisión de trazas y procedimientos ante comportamientos inesperados.


### Avance — Agentes, herramientas y memoria (Unidad 2.4)

ProjectPulse cuenta con un agente desarrollado
mediante LangChain y Gemini, que reutiliza
las cadenas y mecanismos de orquestación
construidos previamente.

El agente permite:

- Analizar textos de seguimiento de proyectos.
- Identificar compromisos y responsables.
- Identificar pendientes y posibles riesgos.
- Mantener memoria temporal entre consultas.
- Validar argumentos de herramientas con Pydantic.
- Preparar propuestas simuladas de actualización.
- Solicitar aprobación o rechazo humano en consola.
- Registrar decisiones y acciones en archivos JSONL.

Las actualizaciones y aprobaciones son simuladas:
no se modifican documentos ni se envían
comunicaciones externas.

#### Ejecutar el agente

Desde la carpeta `src`:

```bash
python agente_projectpulse.py
```

El programa utiliza un texto de prueba y permite
comprobar las herramientas, la memoria, la
validación de argumentos y la supervisión humana.

#### Ejecutar pruebas automáticas

Desde `src`:

```bash
python -m pytest test_cadena_projectpulse.py test_orquestacion_projectpulse.py test_agente_projectpulse.py -v
```

Último resultado verificado: **13 pruebas aprobadas**,
con una advertencia de obsolescencia de LangChain.

#### Trazabilidad

Los registros locales se guardan en:

`src/trazas_projectpulse.jsonl`

Este archivo se encuentra excluido de Git mediante
`.gitignore`, ya que podría contener información
sensible en futuras ejecuciones.

#### Limitaciones

ProjectPulse todavía no incluye integración
operativa con Google Workspace, modificaciones
reales del seguimiento, envío automático de alertas
ni semáforos funcionales.

Las respuestas generadas deben verificarse
contra la documentación original.

Para conocer los controles y restricciones
del agente, consultar
[Límites de autonomía de ProjectPulse](./limites_autonomia_projectpulse.md).


## Gate 2 — RAG, seguridad, gobernanza y observabilidad

### 1. Objetivo del Gate 2

Durante esta etapa se implementó un sistema RAG
(Retrieval-Augmented Generation) que permite a ProjectPulse
consultar documentación de seguimiento de proyectos y generar
respuestas basadas en evidencia documental.

El sistema permite:

- Identificar compromisos, responsables y fechas.
- Consultar el estado actualizado de los compromisos.
- Diferenciar compromisos pendientes y completados.
- Identificar riesgos respaldados por documentos.
- Citar las fuentes utilizadas en cada respuesta.
- Abstenerse cuando la evidencia es insuficiente.
- Filtrar instrucciones sospechosas contenidas en documentos.
- Registrar información técnica de cada consulta.
- Controlar las versiones del prompt mediante aprobación humana.

### 2. Arquitectura del RAG

El pipeline implementado sigue el siguiente flujo:

```mermaid
flowchart TD
    A[Corpus documental] --> B[Fragmentación de documentos]
    B --> C[Generación de embeddings]
    C --> D[Chroma persistente]
    E[Consulta del usuario] --> F[Recuperación de fragmentos]
    D --> F
    F --> G[Filtro de Prompt Injection]
    G --> H{Existe contexto seguro}
    H -->|No| I[Abstención]
    H -->|Sí| J[Construcción del contexto]
    K[Registro de prompts aprobados] --> J
    J --> L[Generación con Gemini]
    L --> M[Validación de citas]
    M --> N[Respuesta y fuentes o abstención]
```

La observabilidad registra las principales etapas del pipeline
mediante eventos estructurados asociados a un mismo trace_id.

### 3. Configuración técnica

| Componente | Configuración |
|---|---|
| Lenguaje | Python 3.13.16 |
| Modelo generativo | gemini-3.1-flash-lite |
| Modelo de embeddings | gemini-embedding-001 |
| Framework | LangChain |
| Base vectorial | Chroma |
| Persistencia | Local |
| Supervisión humana | LangGraph |
| Temperatura | 0 |
| Chunk size | 350 caracteres |
| Chunk overlap | 50 caracteres |
| Recuperación | k=5 |
| Prompt activo al cierre del Gate 2 | V3 |

Las dependencias se encuentran registradas en requirements.txt.

### 4. Corpus documental

Para el Gate 2 se utiliza un corpus piloto ficticio,
inspirado en situaciones habituales de seguimiento de
proyectos de formación tecnológica.

Los documentos se encuentran en:

```text
src/corpus_projectpulse/
```

| Documento | Fecha |
|---|---|
| acta_reunion_01.txt | 23/11/2026 |
| acta_reunion_02.txt | 26/11/2026 |
| informe_avance_01.txt | 27/11/2026 |

El corpus contiene tres documentos y diez fragmentos.

No se utilizan documentos operativos reales ni datos
personales de estudiantes en el corpus de evaluación.

### 5. Ejecutar el pipeline RAG

Después de completar la instalación y configuración
de las credenciales descritas anteriormente, ejecutar
desde la carpeta src:

```bash
python indexar_projectpulse.py
python servicio_rag.py
```

La primera ejecución genera y almacena los embeddings
en una base vectorial persistente de Chroma.

Las ejecuciones posteriores reutilizan el índice existente
e incorporan documentos nuevos sin duplicar aquellos
previamente indexados.

El índice se genera localmente y no se distribuye
mediante GitHub.

Para verificar los fragmentos:

```bash
python inspeccionar_chunks_projectpulse.py
```

Para comprobar la reproducibilidad de los identificadores:

```bash
python probar_reproducibilidad_projectpulse.py
```

Los identificadores de los fragmentos son deterministas,
generados mediante SHA-256, lo que permite reconstruir
el índice y mantener la correspondencia con los casos
de evaluación.

### 6. Ejemplo de funcionamiento

Pregunta:

> ¿Todos los compromisos del programa se encuentran completados?

El sistema identifica, según la documentación ficticia:

| Compromiso | Estado |
|---|---|
| Validación de la nómina de certificación | Pendiente |
| Planificación de la ceremonia | Pendiente |
| Revisión de actividades CORE | Pendiente |
| Entrega del informe de avance | Completado |
| Actualización de registros de asistencia | Completado |

La respuesta generada incluye referencias numéricas
y un listado de las fuentes documentales utilizadas.

Cuando la consulta solicita información inexistente
en el corpus, como el presupuesto total del proyecto,
ProjectPulse responde:

> No se dispone de información suficiente en los
> documentos consultados.

### 7. Evaluación de recuperación

Se definieron ocho casos de evaluación.

Siete contienen evidencia documental identificada
previamente y uno corresponde a una consulta sin
respuesta disponible en el corpus.

La evaluación de recuperación compara cuatro
configuraciones de k sobre los siete casos con evidencia.

| k | Precisión | Recall | F1 promedio |
|---:|---:|---:|---:|
| 3 | 0.429 | 0.664 | 0.465 |
| 5 | 0.429 | 0.900 | 0.529 |
| 7 | 0.327 | 0.936 | 0.448 |
| 10 | 0.257 | 1.000 | 0.384 |

Se seleccionó k=5 porque obtuvo el mayor F1 promedio
entre las configuraciones evaluadas.

Esta configuración alcanza una exhaustividad promedio
del 90 %, aunque todavía existe margen de mejora
en la precisión de recuperación.

Para ejecutar la evaluación:

```bash
python evaluar_recuperacion_projectpulse.py
```

Evidencias:

- [Casos de evaluación](../src/casos_evaluacion_projectpulse.py)
- [Resultados de recuperación](../src/resultados_recuperacion_projectpulse.json)
- [Decisión de recuperación](../src/decision_recuperacion_projectpulse.md)

### 8. Evaluación de respuestas y citas

Se evaluaron ocho respuestas reales de Gemini
utilizando el prompt V3 aprobado.

| Indicador | Resultado |
|---|---:|
| Corrección factual | 8/8 |
| Completitud | 8/8 |
| Cobertura de citas en consultas con evidencia | 7/7 |
| Respaldo documental de citas | 7/7 |
| Abstención correcta | 1/1 |

La revisión documental fue asistida por IA y corresponde
exclusivamente a las respuestas de la ejecución evaluada.

La validación automática verifica que las referencias
numéricas correspondan a fragmentos recuperados.

La comprobación de que las fuentes realmente respaldan
las afirmaciones se realizó mediante revisión documental.

Para generar una nueva evaluación:

```bash
python evaluar_respuestas_projectpulse.py
```

Las nuevas respuestas deben revisarse nuevamente.
Los resultados de una revisión anterior no deben
atribuirse automáticamente a una nueva ejecución.

Evidencias:

- [Respuestas generadas](../src/resultados_respuestas_projectpulse.json)
- [Respuestas revisadas](../src/resultados_respuestas_revisadas_projectpulse.json)

Los resultados corresponden a un corpus piloto pequeño
y no constituyen una garantía general de ausencia
de alucinaciones.

### 9. Decisión de personalización

Se evaluaron tres estrategias de personalización:

| Estrategia | Puntaje |
|---|---:|
| RAG | 5 |
| PEFT | 1 |
| Fine-tuning completo | 0 |

Se seleccionó RAG debido a:

- La actualización frecuente de la documentación.
- La necesidad de citar fuentes verificables.
- La posibilidad de incorporar información nueva
  sin volver a entrenar el modelo.
- La disponibilidad limitada de ejemplos etiquetados.
- La necesidad de realizar iteraciones rápidas.

La personalización del comportamiento del modelo se
complementa mediante prompts especializados y versionados.

PEFT y fine-tuning podrán reevaluarse en etapas futuras
si existe evidencia que justifique su implementación.

Documento de respaldo:

- [Decisión de personalización](../src/decision_personalizacion.md)

### 10. Seguridad contra Prompt Injection

Se implementaron controles para reducir el riesgo de
instrucciones maliciosas presentes en documentos recuperados.

Las medidas incluyen:

- Detección de patrones sospechosos.
- Filtrado antes de enviar el contexto al modelo.
- Exclusión de fragmentos y referencias maliciosas.
- Instrucciones de seguridad en el prompt de sistema.
- Abstención cuando no existe contexto seguro.
- Registro de eventos de seguridad sin almacenar
  el contenido completo de los documentos.

La prueba aislada de seguridad verifica la conservación
de documentos legítimos y la exclusión de contenido
malicioso sin alterar el índice operativo.

```bash
python probar_seguridad_projectpulse.py
```

Resultado verificado: prueba superada.

Estos controles reducen el riesgo de Prompt Injection,
pero no garantizan la detección de todas sus variantes.

### 11. Versionado y gobernanza de prompts

ProjectPulse utiliza un registro persistente de versiones
que conserva el prompt, su huella, autor, fecha,
estado y antecedentes de aprobación.

Durante el Gate 2 se evaluaron tres versiones:

| Versión | Huella | Estado |
|---|---|---|
| V1 | e80bf11908ec | Aprobado |
| V2 | 77de706dafe0 | Rechazado |
| V3 | cba5fd886541 | Aprobado y activo al cierre |

La versión V2 corresponde a una propuesta de prueba
que fue rechazada por supervisión humana.

La versión V3 incorpora instrucciones para identificar
responsables y fechas no informados en los documentos.

La supervisión humana se implementó con LangGraph,
utilizando interrupt y la reanudación del flujo mediante
Command, según la decisión ingresada en consola.

El servicio RAG recupera exclusivamente la última
versión aprobada del prompt.

Archivos principales:

- [Registro de prompts](../src/registro_prompts.py)
- [Flujo de aprobación](../src/versionado_prompt_projectpulse.py)
- [Historial de versiones](../src/prompts/registro_versiones.json)

La aprobación corresponde a un prototipo local.
No incluye autenticación de revisores ni mecanismos
de protección del registro contra modificaciones externas.

### 12. Matriz de riesgos

Se construyó una matriz propia de riesgos utilizando
una escala de probabilidad e impacto de 1 a 5.

El puntaje corresponde a probabilidad por impacto.

| ID | Riesgo | Puntaje | Categoría | Estado del control |
|---|---|---:|---|---|
| R1 | Prompt Injection | 16 | Crítico | Probado |
| R2 | Respuestas sin respaldo | 12 | Alto | Implementado |
| R3 | Exposición de datos personales | 15 | Crítico | Parcialmente implementado |
| R4 | Activación de prompts sin autorización | 8 | Medio | Probado |
| R5 | Fechas o responsables incorrectos | 12 | Alto | Parcialmente implementado |

Cada riesgo dispone de medidas de mitigación,
evidencias y puntos de supervisión correspondientes.

```bash
python matriz_riesgos.py
```

Resultado verificado: matriz validada correctamente.

Los puntos de supervisión incluyen procedimientos
manuales que deberán aplicarse antes de trabajar
con documentación operativa real.

### 13. Observabilidad y trazabilidad

El pipeline registra eventos estructurados en formato JSONL.

Cada consulta recibe un trace_id único que permite
correlacionar los eventos de recuperación, seguridad,
generación, validación de citas y finalización.

Se registran, entre otros:

- Fecha y hora.
- Identificador de consulta.
- Huella del prompt.
- Huellas de la consulta y los fragmentos recuperados.
- Cantidad de fragmentos seguros y descartados.
- Consumo de tokens.
- Costos estimados.
- Validación de referencias.
- Latencia total.
- Errores y abstenciones.

Los logs operativos no almacenan intencionalmente
preguntas, respuestas ni documentos completos.

El archivo local logs_projectpulse.jsonl se encuentra
excluido del repositorio.

Para comprobar el control de privacidad de los logs:

```bash
python probar_privacidad_projectpulse.py
```

Resultado verificado: prueba superada utilizando
datos ficticios.

Evidencias de ejecuciones reales con corpus ficticio:

- [Traza RAG](../src/evidencias_gate2/traza_rag_ejemplo.jsonl)
- [Traza de abstención](../src/evidencias_gate2/traza_abstencion_ejemplo.jsonl)

La prueba de privacidad de logs no constituye una
validación integral de privacidad para producción.

### 14. Costos y rendimiento

Ejemplo de una consulta real ejecutada el 30/11/2026:

| Indicador | Resultado |
|---|---:|
| Tokens de entrada del modelo generativo | 960 |
| Tokens de salida | 262 |
| Tokens totales de generación | 1.222 |
| Tokens de embeddings estimados | 16 |
| Costo estimado de generación | USD 0.000633 |
| Costo estimado de embeddings | USD 0.0000024 |
| Costo total estimado | USD 0.0006354 |
| Latencia total | 2.770,60 ms |

También se consolidaron trece consultas con información
completa de rendimiento:

| Indicador | Resultado |
|---|---:|
| Consultas incluidas | 13 |
| Consultas excluidas por registros incompletos | 11 |
| Latencia promedio | 4.136,05 ms |
| Latencia mediana | 1.857,19 ms |
| Latencia mínima | 1.174,13 ms |
| Latencia máxima | 32.471,51 ms |
| Costo promedio estimado | USD 0.00038981 |
| Costo acumulado estimado | USD 0.00506750 |

Los costos son estimaciones basadas en las tarifas
configuradas durante la evaluación.

El consumo de embeddings de consulta se aproxima
mediante cuatro caracteres por token.

No se incluyen los costos de indexación inicial,
infraestructura ni otros servicios externos.

Estas estimaciones no representan una factura real.

Para realizar nuevas mediciones:

```bash
python evaluar_rendimiento_projectpulse.py
python reporte_rendimiento_projectpulse.py
```

Evidencia:

- [Resultados de rendimiento](../src/resultados_rendimiento_projectpulse.json)

### 15. Pruebas automatizadas y reproducibilidad

Desde la carpeta src:

```bash
python -m pytest -v
```

Resultado verificado el 30/11/2026:

| Componente | Pruebas aprobadas |
|---|---:|
| Agente | 5 |
| Cadena | 1 |
| Orquestación | 7 |
| RAG y gobernanza | 9 |
| Total | 22 |

Se registró una advertencia de obsolescencia relacionada
con RunnableWithMessageHistory de LangChain, sin fallos
en las pruebas ejecutadas.

Validaciones adicionales:

- Reproducibilidad de identificadores: superada.
- Persistencia y actualización incremental: comprobadas.
- Seguridad contra Prompt Injection: superada.
- Privacidad de logs: superada.
- Validación de matriz de riesgos: superada.
- Integridad de dependencias mediante pip check: correcta.

La prueba de reproducibilidad confirmó:

- Tres documentos originales.
- Diez fragmentos generados.
- Identificadores únicos.
- Correspondencia con el índice operativo.
- Correspondencia con el Ground Truth.

### 16. Checklist operativo

Se dispone de un checklist para registrar los controles
técnicos, las verificaciones y los procedimientos
operativos correspondientes al Gate 2.

- [Checklist operativo](../src/checklist_operativo_projectpulse.md)

### 17. Correspondencia con los requisitos del Gate 2

| Requisito | Ponderación | Evidencia principal |
|---|---:|---|
| Pipeline RAG funcional | 25 % | servicio_rag.py e indexar_projectpulse.py |
| Seguridad, versionado y gobernanza | 20 % | Matriz de riesgos, filtro y registro de prompts |
| Calidad de recuperación y citación | 15 % | Evaluaciones de recuperación y respuestas |
| Personalización justificada | 15 % | decision_personalizacion.md |
| Observabilidad y trazabilidad | 15 % | Logs estructurados y trazas de ejemplo |
| Costos, latencia y checklist | 10 % | Resultados de rendimiento y checklist operativo |

La ponderación corresponde a la rúbrica de evaluación
del Gate 2 y no representa una calificación obtenida.

### 18. Limitaciones actuales y evolución futura

ProjectPulse es un prototipo académico y todavía
no corresponde a una aplicación de producción.

Limitaciones actuales:

- Corpus ficticio de tamaño reducido.
- Evaluación realizada sobre un conjunto limitado de consultas.
- Indexación incremental basada en nombres de archivo.
- Los cambios o eliminaciones de documentos existentes
  requieren una gestión explícita del índice.
- Protección contra Prompt Injection basada en patrones
  e instrucciones de seguridad, sin cobertura universal.
- Validación automática de referencias, pero no
  verificación semántica completa de cada afirmación.
- Supervisión humana local sin autenticación de revisores.
- Necesidad de revisar permisos y privacidad antes
  de incorporar documentación operativa real.
- El agente desarrollado en la Unidad 2.4 todavía
  no se encuentra integrado con el nuevo servicio RAG.

Como evolución futura se contempla:

- Integración controlada con Google Workspace.
- Incorporación de documentación operativa autorizada.
- Integración del RAG con el agente ProjectPulse.
- Generación de checklists de seguimiento.
- Semáforos de estado de proyectos.
- Alertas de compromisos y vencimientos.
- Generación asistida de informes de avance.
- Supervisión humana previa a acciones externas.

El propósito final es evolucionar hacia un asistente
inteligente de seguimiento y control de proyectos,
capaz de transformar información documental en
información útil para la toma de decisiones.


### 19. Ensayo de instalación limpia del Gate 2

Fecha: 30/11/2026.

Se realizó un ensayo utilizando un entorno virtual
independiente del entorno habitual de desarrollo.

Configuración del ensayo:

- Sistema operativo: Windows.
- Python: 3.13.16.
- Entorno: .venv_gate2_verificacion.
- Dependencias instaladas desde requirements.txt.
- Conexión real con la API de Gemini.

Resultados:

| Verificación | Resultado |
|---|---|
| Instalación de dependencias | Exitosa |
| pip check | Sin incompatibilidades |
| Pruebas automatizadas | 22/22 aprobadas |
| Tiempo de ejecución de pruebas | 4,02 segundos |
| Pruebas fallidas | 0 |
| Advertencias | 1, por obsolescencia de LangChain |
| Reproducibilidad de identificadores | Correcta |
| Fragmentos verificados | 10 |
| Correspondencia con Ground Truth | Correcta |
| Ejecución real del RAG | Exitosa |
| Prompt utilizado | V3 aprobado |
| Referencias válidas | 5 |
| Referencias inválidas | 0 |
| Latencia de consulta | 4127,27 ms |
| Costo total estimado | USD 0.0006354 |

El ensayo confirma que las dependencias declaradas
permiten ejecutar ProjectPulse desde un entorno
virtual nuevo, utilizando el corpus, el índice
persistido y la configuración local existentes.

La reconstrucción del índice desde los documentos
originales se comprobó previamente mediante una
prueba independiente.

La respuesta generada identificó correctamente
tres compromisos pendientes y dos completados.

Evidencia:

- [Traza de ejecución desde el entorno limpio](../src/evidencias_gate2/traza_instalacion_limpia.jsonl)

## Módulo 3 — API REST de ProjectPulse

ProjectPulse incorpora una interfaz HTTP mediante FastAPI,
reutilizando el servicio RAG desarrollado en el Gate 2.

### Ejecutar el servidor

Desde la raíz del repositorio, con el entorno virtual activo:

```bash
python -m uvicorn servicio.main:app --reload
```

### Endpoints disponibles

| Método | Ruta | Descripción |
|---|---|---|
| GET | /health | Verifica la disponibilidad de la API. |
| POST | /consultas | Procesa consultas mediante el RAG. |
| GET | /docs | Documentación interactiva Swagger. |

### Ejemplo de consulta

```json
{
  "pregunta": "¿Cuáles son los compromisos pendientes?"
}
```

### Validación de entradas

- Campo pregunta obligatorio.
- Longitud mínima de 3 caracteres.
- Longitud máxima de 500 caracteres.
- Eliminación de espacios al inicio y al final.
- Validación del tipo de dato.

### Manejo de errores HTTP

- 404: recurso no encontrado.
- 405: método no permitido.
- 422: entrada inválida.
- 500: error interno controlado.

Los mensajes personalizados evitan devolver el contenido
original de las entradas inválidas y los detalles de las
excepciones internas.

### Pruebas automatizadas

```bash
python -m pytest tests/test_api_projectpulse.py -v
```

Resultados obtenidos el 01/12/2026:

- 13 pruebas ejecutadas.
- 13 pruebas aprobadas.
- 0 pruebas fallidas.
- Tiempo total: 0,30 segundos.

Las pruebas automatizadas utilizan respuestas simuladas del
RAG para evitar llamadas innecesarias a Gemini.

Adicionalmente, se realizaron pruebas manuales mediante
Swagger utilizando el RAG real y documentos simulados,
comprobando la recuperación documental, la identificación
de compromisos y la abstención ante falta de evidencia.