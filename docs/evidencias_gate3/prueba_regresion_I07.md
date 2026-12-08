# Prueba de regresión deliberada — ProjectPulse

Fecha: 8 de diciembre de 2026
Caso: I07
Requisito asociado: RNF-06

## Objetivo

Comprobar que las pruebas internas y externas detectan
la ausencia de una validación del identificador.

## Procedimiento

Se desactivó temporalmente la expresión regular
del parámetro compromiso_id en servicio/main.py.

## Resultados

| Escenario | Esperado | Obtenido | Resultado |
|---|---|---|---|
| Validación activa | 422 | 422 | PASA |
| Validación desactivada - pytest | 422 | 404 | FALLA |
| Validación desactivada - cliente externo | 422 | 404 | FALLA |
| Validación restaurada - pytest | 422 | 422 | PASA |

Durante la prueba deliberada, el cliente externo
obtuvo 11 casos aprobados y 1 fallido.

## Restauración

Se restauró la expresión regular original.

La prueba interna I07 volvió a aprobar en 0.20 segundos.

## Conclusión

Ambos mecanismos de prueba detectaron correctamente
el defecto introducido. La validación fue restaurada
y su funcionamiento se confirmó mediante pytest.