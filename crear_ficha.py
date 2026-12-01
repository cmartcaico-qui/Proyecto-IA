
from pathlib import Path

RUTA = Path("docs/ficha_diseno_funcional.md")

ESQUELETO = """# Ficha de Diseño Funcional — ProjectPulse

## 1. Problema de negocio
[COMPLETAR: quién tiene el problema, qué ocurre actualmente,
cuánto cuesta y qué resultado se espera.]

## 2. Requerimientos y alcance (MVP)

### Requerimientos funcionales
- RF-01: [COMPLETAR]

### Requerimientos no funcionales
- RNF-01: [COMPLETAR]

### Alcance
Imprescindible: [COMPLETAR]
Deseable: [COMPLETAR]
Fuera de alcance: [COMPLETAR]

## 3. Arquitectura de la solución
[COMPLETAR: diagrama, modelo, vector store, orquestación,
exposición y empaquetado.]

## 4. Criterios de aceptación
[PENDIENTE: se completa en el Bloque 34]

## 5. Plan de construcción por hitos
[PENDIENTE: se completa en el Bloque 34]
"""

if RUTA.exists():
    raise SystemExit(
        f"{RUTA} ya existe: no se sobrescribe para no perder tu trabajo."
    )

RUTA.parent.mkdir(parents=True, exist_ok=True)
RUTA.write_text(ESQUELETO, encoding="utf-8")

print("Ficha creada en", RUTA)
