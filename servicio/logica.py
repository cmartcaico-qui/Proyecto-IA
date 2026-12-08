import re
import sys
from pathlib import Path

RUTA_SRC = Path(__file__).resolve().parent.parent / "src"

def responder(pregunta: str) -> tuple[str, list[str]]:
    """
    Conecta la API de ProjectPulse con el servicio RAG
    desarrollado en el Gate 2.
    """

    if str(RUTA_SRC) not in sys.path:
        sys.path.insert(0, str(RUTA_SRC))

    from servicio_rag import responder_consulta

    resultado = responder_consulta(pregunta)

    respuesta = resultado["respuesta"]
    fuentes = resultado["fuentes"]

    # Mantener la correspondencia entre citas y fuentes.
    equivalencias = {
        numero: posicion
        for posicion, numero in enumerate(fuentes, start=1)
    }

    respuesta = re.sub(
        r"\[(\d+)\]",
        lambda cita: (
            f"[{equivalencias[int(cita.group(1))]}]"
            if int(cita.group(1)) in equivalencias
            else cita.group(0)
        ),
        respuesta,
    )

    return respuesta, list(fuentes.values())