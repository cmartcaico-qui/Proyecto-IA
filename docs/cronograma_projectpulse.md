
# Cronograma de construcción — ProjectPulse Gate 3

## 1. Datos de planificación

- Responsable: Cecilia Martínez.
- Equipo de desarrollo: una persona.
- Metodología: ágil, incremental e iterativa.
- Inicio de planificación: 08/12/2026.
- Fecha límite: 18/12/2026.
- Disponibilidad: 3 horas diarias.
- Presupuesto total: 33 horas.
- Construcción e integración: 16.5 horas.
- Pruebas, documentación y defensa: 9.9 horas.
- Margen de imprevistos sin asignar: 6.6 horas.

## 2. Cronograma diario

| Fecha | Hito | Actividad | Horas |
|---|---|---|---:|
| 08/12/2026 | H6 | Cierre de la ficha funcional y documentación del CORE | 3 |
| 09/12/2026 | H1 | Validación de FastAPI, Pydantic y errores HTTP | 3 |
| 10/12/2026 | H2 | Integración y validación del servicio RAG | 2 |
| 10/12/2026 | H3 | Revisión de compromisos y fuentes | 1 |
| 11/12/2026 | H3 | Ajustes y pruebas de reglas de negocio | 3 |
| 12/12/2026 | H3 | Validación de clasificación de vencimientos | 1 |
| 12/12/2026 | H4 | Aprendizaje y empaquetado inicial con Docker | 2 |
| 13/12/2026 | H4 | Configuración y validación del contenedor | 2.5 |
| 13/12/2026 | H5 | Integración inicial del servicio | 0.5 |
| 14/12/2026 | H5 | Pruebas end-to-end y ajustes | 1.5 |
| 14/12/2026 | H6 | Ejecución de pruebas de aceptación | 1.5 |
| 15/12/2026 | H6 | Pruebas de rendimiento, seguridad y privacidad | 3 |
| 16/12/2026 | H6 | Evidencias, README y ensayo de defensa | 2.4 |
| 16/12/2026 | Reserva | Contingencia disponible | 0.6 |
| 17/12/2026 | Reserva | Contingencia disponible | 3 |
| 18/12/2026 | Reserva | Contingencia disponible y fecha límite | 3 |
| Total | | | 33 |

Las horas de contingencia no se asignan anticipadamente
a funcionalidades adicionales.

El cronograma será ajustado según la disponibilidad real,
el avance de las clases y los resultados de las pruebas.

## 3. Carta Gantt

```mermaid
gantt
    title ProjectPulse - Gate 3
    dateFormat YYYY-MM-DD
    axisFormat %d/%m

    section Construcción
    H1 - FastAPI              :h1, 2026-12-09, 1d
    H2 - Integración RAG      :h2, 2026-12-10, 1d
    H3 - Compromisos          :h3, 2026-12-10, 3d
    H4 - Docker               :crit, h4, 2026-12-12, 2d
    H5 - Integración          :h5, 2026-12-13, 2d

    section Calidad y entrega
    H6 - Documentación CORE   :2026-12-08, 1d
    H6 - Pruebas y defensa    :2026-12-14, 3d

    section Contingencia
    Reserva sin asignar       :2026-12-16, 3d
    Fecha límite              :milestone, 2026-12-18, 0d
```

## 4. Seguimiento diario

| Fecha | Hito | Horas planificadas | Horas reales | CA superados | Dificultades | Estado |
|---|---|---:|---:|---|---|---|
| 08/12/2026 | | 3 | | | | |
| 09/12/2026 | | 3 | | | | |
| 10/12/2026 | | 3 | | | | |
| 11/12/2026 | | 3 | | | | |
| 12/12/2026 | | 3 | | | | |
| 13/12/2026 | | 3 | | | | |
| 14/12/2026 | | 3 | | | | |
| 15/12/2026 | | 3 | | | | |
| 16/12/2026 | | 2.4 | | | | |
| 17/12/2026 | Reserva | 0 | | | | |
| 18/12/2026 | Reserva | 0 | | | | |

Estados posibles:

- Pendiente.
- En desarrollo.
- En pruebas.
- Bloqueado.
- Completado.

## 5. Control de hitos

| Hito | Presupuesto | Horas reales | Avance | Estado |
|---|---:|---:|---:|---|
| H1 - FastAPI | 3 | | | |
| H2 - RAG | 2 | | | |
| H3 - Compromisos | 5 | | | |
| H4 - Docker | 4.5 | | | |
| H5 - Integración | 2 | | | |
| H6 - Pruebas y defensa | 9.9 | | | |
| Total planificado | 26.4 | | | |

El estado completado exige superar los criterios de aceptación
correspondientes y conservar sus evidencias.

## 6. Reglas de seguimiento

- Registrar las horas reales al finalizar cada jornada.
- Revisar el esfuerzo pendiente al cierre de cada hito.
- Mantener protegida la reserva de pruebas y defensa.
- Utilizar la contingencia solamente ante desviaciones reales.
- No incorporar funcionalidades deseables sin revisar el presupuesto.
- Evaluar el frontend cuando se revise la unidad correspondiente.
- Mantener la fecha límite del 18 de diciembre de 2026.

## Diagrama PERT y ruta crítica

![Diagrama PERT de ProjectPulse](diagrama_pert.png)

- Ruta crítica: H1 → H3 → H4 → H5 → H6b.
- Duración crítica teórica: 24,07 horas.
- Holgura de H2: 1,83 horas.
- Holgura de H6a: 14,17 horas.
- Esfuerzo individual estimado: 29,4 horas.
- Disponibilidad total: 33 horas.

La ruta crítica representa las dependencias técnicas.
Dado que el proyecto es desarrollado por una sola persona,
el cronograma considera la ejecución secuencial de las
actividades y una disponibilidad de 3 horas diarias.
