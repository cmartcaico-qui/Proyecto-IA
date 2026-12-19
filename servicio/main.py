from fastapi import FastAPI, HTTPException, Path
from typing import Annotated

from servicio.esquemas import (
    Consulta,
    Respuesta,
    EstadoServicio,
    ErrorRespuesta,
    ErrorValidacion
)
from servicio.logica import responder

from servicio.errores import registrar

from datetime import date

from servicio.esquemas import Compromiso

from servicio.compromisos import (
    listar_compromisos,
    obtener_compromiso
)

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
    "/salud",
    tags=["Sistema"],
    summary="Verificar disponibilidad del servicio",
    response_model=EstadoServicio
)
@app.get(
    "/health",
    tags=["Sistema"],
    summary="Verificar disponibilidad de la API",
    response_model=EstadoServicio
)
def health():
    return {"estado": "ok"}

@app.post(
    "/consultas",
    tags=["Consultas"],
    summary="Consultar información de ProjectPulse",
    response_model=Respuesta,
    responses={
        422: {
            "model": ErrorValidacion,
            "description": "Entrada inválida"
        },
        500: {
            "model": ErrorRespuesta,
            "description": "Error interno del servicio"
        }
    }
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
    response_model=list[Compromiso],
    responses={
        422: {
            "model": ErrorValidacion,
            "description": "Fecha de referencia inválida"
        },
        500: {
            "model": ErrorRespuesta,
            "description": "Error interno del servicio"
        }
    }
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

@app.get(
    "/compromisos/{compromiso_id}",
    tags=["Seguimiento"],
    summary="Consultar un compromiso por identificador",
    response_model=Compromiso,
    responses={
        404: {
            "model": ErrorRespuesta,
            "description": "Compromiso no encontrado"
        },
        422: {
            "model": ErrorValidacion,
            "description": "Identificador o fecha inválidos"
        },
        500: {
            "model": ErrorRespuesta,
            "description": "Error interno del servicio"
        }
    }
)
def consultar_compromiso(
    compromiso_id: Annotated[
        str,
        Path(
            pattern=r"^COMP-[0-9]{3}$",
            description="Identificador con formato COMP-000",
            examples=["COMP-001"]
        )
    ],
    fecha_referencia: date | None = None
):
    """
    Devuelve un compromiso individual y su alerta
    de vencimiento según la fecha de referencia.
    """

    compromiso = obtener_compromiso(
        compromiso_id,
        fecha_referencia
    )

    if compromiso is None:
        raise HTTPException(
            status_code=404,
            detail="No se encontró el compromiso solicitado."
        )

    return compromiso