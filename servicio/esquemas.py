from pydantic import BaseModel, Field, ConfigDict
from datetime import date
from typing import Literal

class Consulta(BaseModel):

    # Eliminar espacios al inicio y al final.
    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    pregunta: str = Field(
        description="Pregunta sobre programas o proyectos B2U.",
        examples=["¿Cuáles son los compromisos pendientes?"],
        min_length=3,
        max_length=500
    )

class Respuesta(BaseModel):

    respuesta: str = Field(
        description="Respuesta generada por ProjectPulse."
    )

    fuentes: list[str] = Field(
        description=(
            "Documentos que respaldan la respuesta. "
            "Lista vacía cuando no existe evidencia suficiente."
        )
    )

class Compromiso(BaseModel):

    id: str
    proyecto: str
    compromiso: str
    responsable: str | None
    fecha_limite: date | None

    estado: Literal[
        "pendiente",
        "completado"
    ]

    fuentes: list[str]

    alerta: Literal[
        "vencido",
        "vence_hoy",
        "por_vencer",
        "en_plazo",
        "sin_plazo",
        "completado"
    ]

# Modelo de respuesta para el estado del servicio.
class EstadoServicio(BaseModel):

    estado: Literal["ok"] = Field(
        description="Estado de disponibilidad de ProjectPulse."
    )

# Modelo común para los errores HTTP.
class ErrorRespuesta(BaseModel):

    codigo: str = Field(
        description="Código identificador del error.",
        examples=["no_encontrado"]
    )

    mensaje: str = Field(
        description="Descripción del error para el usuario."
    )

# Detalle de los campos que no superan la validación.
class CampoInvalido(BaseModel):

    campo: str = Field(
        description="Nombre del campo inválido.",
        examples=["pregunta"]
    )

    problema: str = Field(
        description="Motivo del error de validación."
    )

# Modelo específico para los errores HTTP 422.
class ErrorValidacion(ErrorRespuesta):

    campos: list[CampoInvalido] = Field(
        description="Lista de campos que presentan errores."
    )