# Checklist operativo — ProjectPulse Gate 2

## 1. Configuración y entorno

- [x] Entorno virtual Python configurado.
- [x] Conexión con la API de Gemini comprobada.
- [x] Modelo generativo configurado.
- [x] Modelo de embeddings configurado.
- [x] Base vectorial Chroma inicializada.
- [x] Verificar dependencias en requirements.txt.
- [x] Verificar exclusión de credenciales en Git.

## 2. Pipeline RAG

- [x] Corpus piloto de tres documentos ficticios.
- [x] Fragmentación de documentos.
- [x] Generación de embeddings.
- [x] Persistencia del índice vectorial.
- [x] Indexación incremental de documentos nuevos.
- [x] Prevención de duplicados por fuente.
- [x] Recuperación con k=5.
- [x] Generación de respuestas con citas.
- [x] Abstención ante evidencia insuficiente.
- [x] Generación de identificadores deterministas mediante SHA-256.
- [x] Reconstrucción del índice vectorial.
- [x] Verificación de correspondencia entre el índice y el Ground Truth.
- [x] Verificación de reproducibilidad de los diez fragmentos.

## 3. Seguridad y gobernanza

- [x] Filtro contra Prompt Injection.
- [x] Prueba de detección de documento malicioso.
- [x] Exclusión de fragmentos sospechosos.
- [x] Registro persistente de versiones de prompts.
- [x] Aprobación y rechazo mediante supervisión humana.
- [x] Integración de LangGraph.
- [x] Uso exclusivo de versiones aprobadas.
- [x] Matriz de cinco riesgos propios.
- [x] Puntos de supervisión para riesgos altos y críticos.
- [x] Validación automática de la matriz.
- [x] Prueba aislada y reproducible de inyección.
- [ ] Protección integral de datos personales para uso real.

## 4. Calidad de recuperación y generación

- [x] Corpus de evaluación propio.
- [x] Ground Truth definido.
- [x] Evaluación de precisión, recall y F1.
- [x] Comparación de k=3, k=5, k=7 y k=10.
- [x] Selección fundamentada de k=5.
- [x] Evaluación de ocho respuestas.
- [x] Revisión documental de las respuestas.
- [x] Evaluación de cobertura de citas.
- [x] Prueba de abstención.

## 5. Personalización

- [x] Comparación de RAG, Fine-Tuning y PEFT.
- [x] Método de decisión documentado.
- [x] Análisis de sensibilidad.
- [x] Justificación técnica de RAG.
- [x] Evidencia experimental incorporada.

## 6. Observabilidad

- [x] Logs estructurados en JSONL.
- [x] Configuración de rotación de archivos.
- [x] Trace ID único por consulta.
- [x] Correlación de eventos.
- [x] Registro de recuperación documental.
- [x] Registro del filtro de seguridad.
- [x] Registro de generación.
- [x] Registro de tokens.
- [x] Registro de validación de citas.
- [x] Registro de abstención.
- [x] Prueba de privacidad de logs.
- [x] Exclusión de logs operativos mediante .gitignore.
- [x] Resguardo de evidencia de una ejecución real del RAG.
- [x] Resguardo de evidencia de abstención.
- [x] Revisión de privacidad de las trazas seleccionadas.

## 7. Costos y rendimiento

- [x] Medición precisa de latencia.
- [x] Registro de tokens reales de generación.
- [x] Tarifas oficiales de referencia.
- [x] Cálculo estimado del costo de generación.
- [x] Estimación del costo de embeddings.
- [x] Consolidación de métricas por trace ID.
- [x] Evaluación de rendimiento de ocho consultas.
- [x] Reporte consolidado de rendimiento.

## 8. Resultados experimentales

### Recuperación

- Precisión promedio: 42,9%.
- Recall promedio: 90,0%.
- F1 promedio: 52,9%.
- Configuración seleccionada: k=5.

### Generación

- Consultas evaluadas: 8.
- Corrección factual: 8/8.
- Completitud: 8/8.
- Cobertura de citas: 7/7.
- Respaldo de citas a nivel documental: 7/7.
- Abstención correcta: 1/1.

### Rendimiento

- Consultas registradas: 24.
- Consultas con métricas completas: 13.
- Consultas excluidas de los promedios: 11.
- Latencia promedio: 4136.05 ms.
- Latencia mediana: 1857.19 ms.
- Latencia mínima: 1174.13 ms.
- Latencia máxima: 32471.51 ms.
- Costo promedio estimado: USD 0.00038981.
- Costo acumulado estimado: USD 0.00506750.
- Última evaluación: 8 consultas sin errores técnicos.

## 9. Procedimiento ante incidentes

| Incidente | Acción |
|---|---|
| Fallo de conexión con Gemini | Revisar conexión, credenciales y disponibilidad del servicio. |
| Índice vectorial no disponible | Verificar la ruta y ejecutar la indexación. |
| Prompt Injection | Descartar fragmentos sospechosos y revisar el documento. |
| Ausencia de evidencia | Abstenerse de responder. |
| Referencias inválidas | No entregar la respuesta como información verificada. |
| Prompt sin aprobación | Impedir su utilización. |
| Datos personales | Requerir revisión antes de indexar o compartir. |
| Latencia elevada | Revisar los eventos asociados al trace ID. |
| Consumo elevado | Revisar tokens, contexto recuperado y configuración de k. |


## 10. Verificaciones finales de entrega

- [x] Actualizar requirements.txt.
- [x] Verificar dependencias mediante pip check.
- [x] Ejecutar pruebas automatizadas: 22 de 22 aprobadas.
- [x] Verificar reproducibilidad de identificadores del índice.
- [x] Ejecutar prueba aislada de Prompt Injection.
- [x] Validar matriz de riesgos actualizada.
- [x] Revisar documentación y limitaciones.
- [x] Actualizar README.
- [x] Configurar exclusión de credenciales, logs y bases vectoriales.
- [x] Revisar evidencias de observabilidad.
- [x] Retirar enlaces internos de la versión actual de la documentación.
- [ ] Verificar permisos de documentos internos referenciados en commits anteriores.
- [x] Verificar instalación limpia de dependencias y ejecución desde un entorno virtual independiente.
- [x] Confirmar 22 de 22 pruebas aprobadas en el entorno de verificación.
- [x] Confirmar ejecución real del RAG desde el entorno de verificación.
- [x] Revisar definitivamente los archivos incluidos en Git.
- [x] Realizar commit final del Gate 2.
- [x] Publicar cambios en GitHub.
- [x] Verificar entrega publicada.

Resultado de pruebas automatizadas:

- Fecha: 30/11/2026.
- Pruebas ejecutadas: 22.
- Pruebas aprobadas: 22.
- Pruebas fallidas: 0.
- Advertencias: 1, por obsolescencia de RunnableWithMessageHistory.
- Tiempo de ejecución: 2,65 segundos.


## 11. Alcance y limitaciones

ProjectPulse se encuentra en etapa de prototipo funcional.

Las evaluaciones se realizaron utilizando un corpus reducido
de tres documentos ficticios de seguimiento de proyectos.

Los resultados no garantizan el mismo desempeño con
documentación real o volúmenes mayores de información.

El costo de generación se estima utilizando los tokens
informados por Gemini. El costo de embeddings utiliza una
aproximación de cuatro caracteres por token.

Las tarifas utilizadas corresponden al nivel estándar de pago
de Gemini API y fueron consultadas el 30 de noviembre de 2026.

Fuente:
https://ai.google.dev/gemini-api/docs/pricing

La revisión de privacidad comprueba que los datos originales
de la consulta evaluada no aparecen en los logs, pero no
garantiza la protección integral de datos personales.

La aprobación humana con LangGraph se encuentra implementada
para el versionado de prompts. Otros puntos de supervisión
documentados en la matriz son controles manuales o pendientes.

La incorporación de documentación operativa real será una
etapa posterior, sujeta a autorización y revisión de privacidad.