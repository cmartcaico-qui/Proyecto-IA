# Validación del manejo de secretos — R10

## 1. Objetivo

Verificar que ProjectPulse gestione las credenciales mediante variables de entorno, evitando su incorporación al repositorio Git y a la imagen Docker.

## 2. Controles implementados

- Variables sensibles almacenadas localmente en `.env`.
- Exclusión de `.env` mediante `.gitignore`.
- Exclusión de credenciales del contexto de construcción mediante `.dockerignore`.
- Archivo `.env.example` versionado como referencia de configuración.
- Inyección de GEMINI_API_KEY mediante Docker Compose durante la ejecución.
- Ejecución del contenedor con un usuario sin privilegios administrativos.

## 3. Auditoría del repositorio

Se realizó una inspección local de los objetos Git alcanzables desde las referencias existentes, utilizando git rev-list y git cat-file.

La revisión consideró patrones asociados a:

- Google API keys.
- Tokens de GitHub.
- Identificadores de acceso AWS.
- Claves privadas.
- Coincidencias con la credencial actual de Gemini.

La auditoría no imprimió los valores de las credenciales.

| Indicador | Resultado |
|---|---:|
| Objetos Git revisados | 468 |
| Coincidencias detectadas | 0 |

Resultado obtenido:

PASA: no se detectaron los patrones evaluados.

Se verificó adicionalmente que `.env` está excluido de Git, que `.env.example` está versionado y que no existen commits asociados al archivo `.env` ubicado en la raíz del repositorio dentro de las referencias examinadas.

## 4. Validación de Docker

Se ejecutó un contenedor temporal a partir de la imagen projectpulse:0.1, sin suministrarle el archivo `.env`.

| Verificación | Resultado |
|---|---|
| GEMINI_API_KEY incorporada en el entorno de la imagen | False |
| Archivos .env dentro de /app | 0 |

Posteriormente, se comprobó el contenedor operativo levantado mediante Docker Compose.

| Verificación | Resultado |
|---|---|
| Credencial disponible durante la ejecución | True |

Los resultados son coherentes con la configuración de inyección de secretos durante la ejecución, en lugar de incorporarlos a la imagen.

## 5. Limitaciones

- La auditoría está limitada a los patrones de credenciales evaluados.
- No garantiza la detección de secretos con formatos desconocidos o contenidos codificados.
- La inspección cubre los objetos Git alcanzables desde las referencias locales, no objetos eliminados ni copias externas.
- La verificación de Docker no constituye un análisis forense de todas las capas históricas de la imagen.
- No se exponen credenciales en esta evidencia.

## 6. Conclusión

ProjectPulse implementa mecanismos de separación de código y credenciales, exclusión de archivos sensibles e inyección de secretos durante la ejecución.

Las verificaciones realizadas no identificaron coincidencias con los patrones de secretos examinados en Git ni credenciales incorporadas directamente en el entorno de la imagen Docker.

La evidencia respalda el cumplimiento de R10 dentro del alcance de las comprobaciones realizadas.

## 7. Verificación de la plantilla de configuración

Se comprobó que `.env.example` no contenía la credencial
actual de Gemini. Se dejó la variable GEMINI_API_KEY sin
valor, exigiendo que cada usuario configure su propia
credencial en el archivo `.env`.