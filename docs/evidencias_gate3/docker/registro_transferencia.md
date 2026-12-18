# Registro de prueba de transferencia — ProjectPulse

- Autora: Cecilia Martínez Caico.
- Fecha: 18 de diciembre de 2026.
- Versión: 0.1.0.
- Commit evaluado: ca4e033.
- Resultado funcional: satisfactorio.

## 1. Objetivo

Comprobar que ProjectPulse puede reconstruirse y ejecutarse desde una
copia limpia del repositorio utilizando las dependencias declaradas,
el corpus documental original y las instrucciones técnicas disponibles.

## 2. Condiciones del ensayo

La prueba se realizó en el mismo computador utilizado para el
desarrollo, pero con una copia independiente del repositorio,
una imagen reconstruida y un volumen vectorial nuevo.

Se conservó el entorno original de ProjectPulse durante todo el ensayo.

| Componente | Desarrollo | Transferencia |
|---|---|---|
| Repositorio | plantilla-repositorio-base | ProjectPulse-transferencia |
| Imagen | projectpulse:0.1 | projectpulse-transferencia:0.1 |
| Puerto | 8000 | 8001 |
| Volumen | projectpulse_chroma | projectpulse_transferencia_chroma_v2 |
| Estado final | Healthy | Healthy |

Se utilizó una configuración temporal de Docker Compose para modificar
exclusivamente el nombre del proyecto, la imagen, el puerto y el
volumen, evitando interferencias con el entorno original.

## 3. Procedimiento

1. Clonar el repositorio local desde el commit ca4e033.
2. Comprobar la ausencia de credenciales y entorno virtual previos.
3. Configurar el archivo .env con una credencial propia y válida.
4. Validar la configuración de Docker Compose.
5. Crear un volumen externo independiente.
6. Construir la imagen mediante Docker Compose con --no-cache.
7. Reconstruir el índice documental desde el corpus original.
8. Repetir la indexación para verificar la persistencia.
9. Iniciar la API de transferencia en el puerto 8001.
10. Verificar el endpoint /health.
11. Ejecutar dos veces los 26 escenarios end-to-end.

El cliente de pruebas utilizó el entorno virtual del proyecto
original, exclusivamente para realizar peticiones HTTP.

La aplicación evaluada se ejecutó completamente dentro de su
nuevo contenedor.

## 4. Reconstrucción del índice documental

| Indicador | Primera ejecución exitosa | Segunda ejecución |
|---|---:|---:|
| Fragmentos existentes | 0 | 10 |
| Documentos nuevos | 3 | 0 |
| Fragmentos finales | 10 | 10 |
| Código de salida | 0 | 0 |

Documentos indexados:

- acta_reunion_01.txt
- acta_reunion_02.txt
- informe_avance_01.txt

Se confirmó que el índice puede reconstruirse desde los documentos
originales y que la segunda ejecución no duplica los fragmentos.

## 5. Validación funcional

La API de transferencia respondió correctamente en:

http://127.0.0.1:8001

El endpoint /health devolvió HTTP 200 y el estado ok.

Se reutilizó ejecutar_escenarios.py, redirigiendo temporalmente la
variable URL_BASE al puerto 8001, sin modificar el archivo original.

| Comprobación | Resultado |
|---|---|
| Disponibilidad del servicio | Correcta |
| Consulta documental | Correcta |
| Recuperación de fuentes | Correcta |
| Gestión de compromisos | Correcta |
| Clasificación de vencimientos | Correcta |
| Abstención | Correcta |
| Validaciones de entrada | Correctas |
| Bloqueo de inyección | Correcto |
| Primera corrida | 26 de 26 |
| Segunda corrida | Mismos resultados |
| Código de salida | 0 |

La repetibilidad corresponde a los resultados de evaluación de los
escenarios y no implica respuestas generativas textualmente idénticas.

## 6. Tiempos registrados

| Etapa | Segundos |
|---|---:|
| Construcción de imagen | 82,931 |
| Indexación desde cero | 6,455 |
| Verificación de persistencia | 4,413 |
| Inicio de la API | 6,597 |
| Dos corridas end-to-end | 31,110 |
| Total acumulado de etapas exitosas | 131,506 |

Este total equivale aproximadamente a 2 minutos y 11,51 segundos.

No incluye configuración manual, tiempos de diagnóstico, intentos
fallidos ni esperas entre etapas.

Por lo tanto, no representa el tiempo integral de transferencia
desde el inicio del procedimiento.

## 7. Incidencia detectada

### INC-TRANSFER-001: Rechazo inicial de credenciales

Durante el primer intento de indexación, Gemini devolvió un
error HTTP 400 con motivo API_KEY_INVALID.

El entorno había identificado correctamente los tres documentos
del corpus, pero no completó exitosamente la generación de embeddings.

Se realizaron las siguientes comprobaciones:

- Revisión de la configuración local de credenciales.
- Comparación mediante huellas de las credenciales recibidas por
  ambos contenedores, sin exponer sus valores.
- Generación de embeddings independientemente en los dos entornos.
- Confirmación de vectores de 3072 dimensiones en ambos casos.

Una ejecución posterior encontró diez fragmentos existentes,
sin que pudiera establecerse con certeza cuándo se habían generado.

Para eliminar esa incertidumbre, se creó un segundo volumen vacío
y se repitió la indexación.

La nueva ejecución incorporó los tres documentos y generó diez
fragmentos correctamente.

La causa exacta del rechazo inicial no fue determinada.
No fue necesario modificar el código ni reconstruir la imagen
para completar la indexación exitosa.

Estado: ensayo completado satisfactoriamente después del diagnóstico.

## 8. Reproducibilidad y limitaciones

Se comprobó la reconstrucción funcional de ProjectPulse mediante
una copia limpia del repositorio, una imagen independiente y un
volumen de almacenamiento nuevo.

La construcción reinstaló las dependencias mediante --no-cache,
aunque la imagen base pudo reutilizarse localmente.

El ensayo se realizó por la propia autora en el mismo computador
y no constituye una prueba de transferencia realizada por un
evaluador externo.

Se utilizó una configuración temporal para aislar ambos entornos.

La validación funcional reutilizó el cliente Python existente.
No se realizó una instalación independiente de todas las
dependencias de desarrollo del cliente de pruebas.

Los datos evaluados fueron simulados.

## 9. Conclusión

ProjectPulse pudo reconstruirse y ejecutarse en un entorno
contenerizado independiente del entorno habitual de desarrollo.

Se verificaron la instalación de dependencias, la generación de
embeddings, la persistencia del índice documental, la disponibilidad
de la API y la ejecución repetible de los 26 escenarios.

El resultado constituye evidencia de reproducibilidad funcional
y transferencia técnica del MVP en las condiciones evaluadas.

## 10. Evidencias visuales

### Contenedores independientes

![Entornos de desarrollo y transferencia activos](04_transferencia_contenedores.png)

### Imágenes Docker

![Imágenes independientes de ProjectPulse](05_transferencia_imagenes.png)

### Volúmenes persistentes

![Volúmenes de almacenamiento de ChromaDB](06_transferencia_volumenes.png)