import logging

from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException


logger = logging.getLogger("projectpulse.servicio")


CODIGOS = {
    404: "no_encontrado",
    405: "metodo_no_permitido"
}


MENSAJES = {
    "missing": "El campo es obligatorio.",
    "string_type": "Debe ingresar un texto.",
    "string_too_short": "Debe contener al menos 3 caracteres.",
    "string_too_long": "No debe superar los 500 caracteres.",
    "json_invalid": "El formato JSON no es válido."
}


def error(estado: int, codigo: str, mensaje: str, **extra):

    contenido = {
        "codigo": codigo,
        "mensaje": mensaje,
        **extra
    }

    return JSONResponse(
        status_code=estado,
        content=contenido
    )


async def error_http(request, exc: HTTPException):

    codigo = CODIGOS.get(
        exc.status_code,
        f"http_{exc.status_code}"
    )

    return error(
        exc.status_code,
        codigo,
        str(exc.detail)
    )


async def entrada_invalida(request, exc: RequestValidationError):

    campos = []

    for e in exc.errors():

        partes = [
            p for p in e["loc"][1:]
            if isinstance(p, str)
        ]

        campos.append({
            "campo": ".".join(partes) or "cuerpo",
            "problema": MENSAJES.get(
                e["type"],
                "El valor ingresado no es válido."
            )
        })

    return error(
        422,
        "entrada_invalida",
        "La petición no cumple el formato esperado.",
        campos=campos
    )


async def error_interno(request, exc: Exception):

    logger.error(
        "Error interno en %s %s: %s",
        request.method,
        request.url.path,
        type(exc).__name__
    )

    return error(
        500,
        "error_interno",
        "Ocurrió un error inesperado en ProjectPulse."
    )


def registrar(app):

    app.add_exception_handler(
        HTTPException,
        error_http
    )

    app.add_exception_handler(
        RequestValidationError,
        entrada_invalida
    )

    app.add_exception_handler(
        Exception,
        error_interno
    )