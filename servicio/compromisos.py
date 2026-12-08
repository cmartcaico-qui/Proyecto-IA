import json
from pathlib import Path
from datetime import date


RUTA_DATOS = (
    Path(__file__).resolve().parent.parent
    / "datos"
    / "compromisos.json"
)

# Horizonte de alerta definido en RF-05.
# Se consideran 7 días calendario.
DIAS_ALERTA = 7


def cargar_compromisos():

    with RUTA_DATOS.open(encoding="utf-8") as archivo:
        return json.load(archivo)


def clasificar_vencimiento(
    compromiso: dict,
    fecha_referencia: date
) -> str:

    if compromiso["estado"] == "completado":
        return "completado"

    if not compromiso["fecha_limite"]:
        return "sin_plazo"

    fecha_limite = date.fromisoformat(
        compromiso["fecha_limite"]
    )

    dias_restantes = (
        fecha_limite - fecha_referencia
    ).days

    if dias_restantes < 0:
        return "vencido"

    if dias_restantes == 0:
        return "vence_hoy"

    if dias_restantes <= DIAS_ALERTA:
        return "por_vencer"

    return "en_plazo"


def listar_compromisos(
    fecha_referencia: date | None = None
) -> list[dict]:

    if fecha_referencia is None:
        fecha_referencia = date.today()

    compromisos = cargar_compromisos()

    resultado = []

    for compromiso in compromisos:

        registro = compromiso.copy()

        registro["alerta"] = clasificar_vencimiento(
            compromiso,
            fecha_referencia
        )

        resultado.append(registro)

    return resultado

def obtener_compromiso(
    compromiso_id: str,
    fecha_referencia: date | None = None
) -> dict | None:

    compromisos = listar_compromisos(fecha_referencia)

    for compromiso in compromisos:

        if compromiso["id"] == compromiso_id:
            return compromiso

    return None