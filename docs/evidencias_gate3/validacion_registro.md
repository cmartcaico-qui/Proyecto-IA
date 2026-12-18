# Validación del registro de ejecución

## 1. Identificación

- Proyecto: ProjectPulse.
- Fecha: 18 de diciembre de 2026.
- Commit evaluado: 5cf3446.
- Verificador: verificar_registro.py.
- Registro: docs/registro_ejecucion.md.

## 2. Resultado de la ejecución real

- Escenarios end-to-end: 26 de 26 cumplidos.
- Pruebas automatizadas: 213 aprobadas, 0 fallidas.
- Verificador del registro: 6 de 6 comprobaciones.
- Código de salida: 0.
- Contenedor Docker: healthy.
- Modelo de IA: Gemini real, sin respaldo.

## 3. Pruebas negativas integradas

| ID | Defecto provocado | Regla | Resultado |
|---|---|---|---|
| PN-REG-01 | Sección manual con marca pendiente | REG-2 | Detectado |
| PN-REG-02 | Tabla con 25 aprobados y resumen con 26 | REG-4 | Detectado |
| PN-REG-03 | Referencia a un commit anterior con diferencias de código | REG-3 | Detectado |

En los tres casos, el verificador obtuvo 5 de 6
comprobaciones y rechazó el registro alterado.

Las pruebas se realizaron sobre copias temporales,
sin modificar la evidencia original.

## 4. Validaciones adicionales

Durante la construcción del verificador se comprobó
la detección de:

- Ausencia del documento.
- Commit inexistente.
- Ejecución con cambios sin confirmar.
- Escenarios faltantes.
- Pruebas automatizadas fallidas.
- Componentes de respaldo no declarados.
- Credenciales ficticias.

## 5. Defecto identificado y corregido

La expresión regular inicial de REG-4 no reconocía
los guiones de los identificadores de ProjectPulse.

Se reprodujo el defecto con los 26 escenarios reales,
se corrigió el patrón y se repitieron satisfactoriamente
las cuatro pruebas de coherencia de cifras.

## 6. Limitaciones

- El verificador comprueba coherencia documental,
  no la veracidad independiente de las evidencias.
- La detección de secretos está limitada a patrones.
- La comprobación de vigencia compara commits confirmados.
- La prueba negativa de vigencia reutilizó commits
  existentes en lugar de generar un cambio artificial.
- El prerrequisito EJE permanece en 3 de 5.
- La revisión independiente por un compañero está pendiente.
