import sys
from pathlib import Path


# Obtener la raiz del proyecto

RAIZ_PROYECTO = Path(__file__).resolve().parents[2]


# Obtener la carpeta de los componentes RAG

RUTA_SRC = RAIZ_PROYECTO / "src"


# Incorporar src a las rutas de importación

if str(RUTA_SRC) not in sys.path:

    sys.path.insert(0, str(RUTA_SRC))