from fastapi import FastAPI

from servicio.esquemas import Consulta, Respuesta
from servicio.logica import responder

from servicio.errores import registrar

from datetime import date
from servicio.esquemas import Compromiso
from servicio.compromisos import listar_compromisos

app = FastAPI(
    title="ProjectPulse API",
    description=(
        "Asistente de gestión y seguimiento de "
        "programas educativos y proyectos B2U."
    ),
    version="0.1.0"
)

registrar(app)

@app.get(
    "/health",
    tags=["Sistema"],
    summary="Verificar disponibilidad de la API"
)
def health():
    return {"estado": "ok"}

@app.post(
    "/consultas",
    tags=["Consultas"],
    summary="Consultar información de ProjectPulse",
    response_model=Respuesta
)
def consultar(datos: Consulta):
    """
    Recibe una pregunta en lenguaje natural y devuelve
    una respuesta respaldada por fuentes documentales.
    """

    respuesta, fuentes = responder(datos.pregunta)

    return Respuesta(
        respuesta=respuesta,
        fuentes=fuentes
    )

@app.get(
    "/compromisos",
    tags=["Seguimiento"],
    summary="Consultar compromisos y vencimientos",
    response_model=list[Compromiso]
)
def consultar_compromisos(
    fecha_referencia: date | None = None
):
    """
    Devuelve los compromisos registrados y su situación
    respecto de la fecha límite.

    Si no se indica una fecha de referencia,
    se utiliza la fecha actual del servidor.
    """

    return listar_compromisos(fecha_referencia)