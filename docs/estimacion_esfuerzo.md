# Estimación del esfuerzo — ProjectPulse

## 1. Contexto de desarrollo

ProjectPulse es desarrollado individualmente por Cecilia Martínez,
profesional con experiencia en gestión de proyectos y conocimiento
del negocio B2U, actualmente en formación en programación e
inteligencia artificial generativa.

La estimación considera el proceso de aprendizaje, implementación,
integración, resolución de errores, pruebas, documentación y
preparación de la defensa técnica.

## 2. Metodología de estimación

Se utiliza un enfoque ágil, incremental e iterativo, complementado
con las siguientes herramientas:

- PERT: estimación del esfuerzo mediante tres puntos.
- COCOMO II: factores de ajuste asociados a la experiencia técnica.
- CPM: identificación de dependencias, ruta crítica y holguras.
- Presupuesto de alcance: priorización de funcionalidades según
  las horas efectivamente disponibles.
- Carta Gantt: planificación temporal y seguimiento del avance.

## 3. Calculadora de estimación de horas

Herramienta de referencia: Estimador de horas para proyectos
individuales de IA, presentado por Cynthia Castillo.

URL:
https://claude.ai/artifact/Sg9QF2PEsn6NzgvkR6JCTr

Configuración utilizada:

- Perfil: Junior.
- Factor de experiencia: 1.38.
- Complejidad baja: factor 0.6.
- Complejidad media: factor 1.0.
- Complejidad alta: factor 1.6.

### Estimación integral del proyecto sin frontend

| Componente | Horas estimadas |
|---|---:|
| Conexión con modelos y prompts | 3.0 |
| LangChain, embeddings, Chroma y RAG | 12.3 |
| LangGraph y supervisión humana | 9.7 |
| FastAPI y Docker | 8.5 |
| Pruebas y entrega | 6.3 |
| Total informado por la calculadora | 39.7 |

Las cifras individuales están redondeadas.

### Comparación de escenarios

| Escenario | Optimista | Esperado | Pesimista |
|---|---:|---:|---:|
| Proyecto integral sin frontend | 17.7 | 39.7 | 73.4 |
| Proyecto integral con frontend | 19.9 | 44.4 | 82.2 |
| Trabajo restante sin frontend | 7.3 | 16.5 | 30.6 |
| Trabajo restante con frontend | 9.5 | 21.3 | 39.5 |

Estas cifras representan estimaciones de referencia y no horas
efectivamente trabajadas.

La calculadora no contempla de forma específica las reglas de
negocio de ProjectPulse ni todas las actividades académicas
requeridas para la defensa del Gate 3.

## 4. Estimación PERT ajustada al proyecto

Fórmula:

E = (O + 4M + P) / 6

Donde:

- O: estimación optimista.
- M: estimación más probable.
- P: estimación pesimista.
- E: esfuerzo esperado.

| Hito | Optimista | Probable | Pesimista | PERT |
|---|---:|---:|---:|---:|
| H1 - FastAPI | 2 | 3 | 5 | 3.17 |
| H2 - Integración RAG | 1 | 2 | 5 | 2.33 |
| H3 - Compromisos y vencimientos | 2 | 4 | 7 | 4.17 |
| H4 - Docker | 3 | 6 | 12 | 6.50 |
| H5 - Integración y ajustes finales | 1 | 3 | 7 | 3.33 |
| Total construcción | 9 | 18 | 36 | 19.50 |

Las estimaciones de esta tabla son supuestos conservadores
ajustados al avance del proyecto y al perfil técnico de la
desarrolladora.

## 5. Disponibilidad real

Fecha de inicio de planificación: 08/12/2026.
Fecha límite: 18/12/2026.
Disponibilidad diaria: 3 horas.
Días considerados: 11.

| Concepto | Porcentaje | Horas |
|---|---:|---:|
| Construcción e integración | 50% | 16.5 |
| Pruebas, documentación y defensa | 30% | 9.9 |
| Margen de imprevistos | 20% | 6.6 |
| Total | 100% | 33.0 |

La planificación supone disponibilidad durante los once días,
incluyendo fines de semana.

## 6. Presupuesto de alcance

El script presupuesto_alcance.py selecciona los cinco
requerimientos funcionales imprescindibles y el empaquetado
mediante Docker.

| Componente | Horas |
|---|---:|
| RF-01 - API de consultas | 3 |
| RF-02 - Citación de fuentes | 1 |
| RF-03 - Identificación de compromisos | 3 |
| RF-04 - Abstención | 1 |
| RF-05 - Clasificación de vencimientos | 2 |
| RNF-05 - Docker | 4.5 |
| Integración adicional | 2 |
| Total construcción e integración | 16.5 |

Docker incorpora el factor 1.5 por tratarse de una tecnología
nueva para la desarrolladora.

## 7. Plan de construcción

| Hito | Horas asignadas | Dependencias |
|---|---:|---|
| H1 - FastAPI | 3 | Ninguna |
| H2 - RAG | 2 | H1 |
| H3 - Compromisos | 5 | H1 |
| H4 - Docker | 4.5 | H2, H3 |
| H5 - Integración | 2 | H4 |
| H6 - Pruebas, documentación y defensa | 9.9 | H5 para la validación final |
| Total planificado | 26.4 | |
| Margen de imprevistos sin asignar | 6.6 | |
| Presupuesto total | 33.0 | |

Las horas asignadas corresponden al presupuesto de trabajo,
no a una garantía de duración.

Las actividades de prueba y documentación se realizan
incrementalmente, aunque la validación final depende de la
integración completa del servicio.

## 8. Riesgos de planificación

| Riesgo | Impacto | Medida de mitigación |
|---|---|---|
| Baja experiencia en Docker | Alto | Estudiar la unidad correspondiente y empaquetar de forma incremental. |
| Errores de integración | Alto | Reutilizar componentes existentes y ejecutar pruebas al cierre de cada hito. |
| Respuestas incorrectas del modelo | Alto | Aplicar criterios de aceptación y pruebas positivas y negativas. |
| Disponibilidad inferior a tres horas diarias | Alto | Revisar el cronograma y priorizar el alcance imprescindible. |
| Incorporación de frontend | Medio-alto | Mantenerlo fuera del compromiso actual hasta revisar las exigencias del curso. |
| Dificultades en la defensa técnica | Alto | Reservar tiempo para comprender el código y ensayar la presentación. |

## 9. Brecha de estimación

La estimación PERT conservadora de construcción es de 19.5 horas,
mientras que el presupuesto disponible para esta actividad es de
16.5 horas.

Existe, por lo tanto, una brecha de 3 horas.

Esta diferencia constituye un riesgo de planificación y no se
considera resuelta por el hecho de que el presupuesto de alcance
supere su verificación automática.

Se gestionará mediante la reutilización de código existente,
el control del esfuerzo real y la revisión incremental de las
estimaciones.

No se reducirá anticipadamente la reserva de pruebas ni se
asignará el margen de imprevistos a funcionalidades adicionales.

## 10. Control y seguimiento

Al finalizar cada jornada se registrará:

- Hito trabajado.
- Actividad ejecutada.
- Horas planificadas.
- Horas reales.
- Criterios de aceptación comprobados.
- Evidencias obtenidas.
- Dificultades detectadas.
- Esfuerzo restante estimado.
- Acciones para la siguiente jornada.

Las estimaciones serán revisadas al cierre de cada hito,
manteniendo la fecha límite y priorizando los requerimientos
imprescindibles del MVP.
