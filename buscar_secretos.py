import re

# Detectar claves con el formato de Google.

CLAVE_GOOGLE = re.compile(
    r"AIza[0-9A-Za-z_\-]{35}"
)

# Detectar nombres de variables sensibles.

NOMBRE = (
    r"[A-Z_]*(?:KEY|TOKEN|SECRET|PASSWORD)[A-Z0-9_]*"
)

# Detectar asignaciones con valores potencialmente sensibles.

ASIGNACION = re.compile(
    rf"\b{NOMBRE}\s*=\s*[\"']?([A-Za-z0-9_\-+/=]{{8,}})"
)
