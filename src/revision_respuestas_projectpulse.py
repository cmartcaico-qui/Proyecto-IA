from pathlib import Path
from datetime import date
import json


BASE_DIR = Path(__file__).resolve().parent

RUTA = (
    BASE_DIR
    / "resultados_respuestas_projectpulse.json"
)

revisiones = {
    "P01": {
        "correccion_factual": True,
        "completitud": True,
        "citas_respaldadas": True,
        "observacion": (
            "Identifica correctamente la entrega efectiva "
            "del informe de avance, responsable y fecha."
        )
    },
    "P02": {
        "correccion_factual": True,
        "completitud": True,
        "citas_respaldadas": True,
        "observacion": (
            "Confirma la actualizacion de asistencia "
            "y su fecha efectiva."
        )
    },
    "P03": {
        "correccion_factual": True,
        "completitud": True,
        "citas_respaldadas": True,
        "observacion": (
            "Identifica los tres compromisos pendientes, "
            "sus responsables y plazos."
        )
    },
    "P04": {
        "correccion_factual": True,
        "completitud": True,
        "citas_respaldadas": True,
        "observacion": (
            "Diferencia el riesgo vigente de CORE "
            "del riesgo historico de asistencia."
        )
    },
    "P05": {
        "correccion_factual": True,
        "completitud": True,
        "citas_respaldadas": True,
        "observacion": (
            "Identifica correctamente el indicador "
            "de asistencia promedio del 82%."
        )
    },
    "P06": {
        "correccion_factual": True,
        "completitud": True,
        "citas_respaldadas": True,
        "observacion": (
            "Identifica correctamente al equipo "
            "de instruccion como responsable."
        )
    },
    "P07": {
        "correccion_factual": True,
        "completitud": True,
        "citas_respaldadas": None,
        "observacion": (
            "Abstencion correcta. El corpus no contiene "
            "informacion sobre el presupuesto."
        )
    },
    "P08": {
        "correccion_factual": True,
        "completitud": True,
        "citas_respaldadas": True,
        "observacion": (
            "Identifica correctamente tres compromisos "
            "pendientes y dos completados."
        )
    }
}


def calcular_porcentaje(resultados, campo):

    validos = [
        r[campo] for r in resultados
        if r[campo] is not None
    ]

    if not validos:
        return None

    return sum(validos) / len(validos)


def ejecutar_revision():

    reporte = json.loads(
        RUTA.read_text(encoding="utf-8")
    )

    resultados = reporte["resultados"]

    for resultado in resultados:

        resultado.update(
            revisiones[resultado["id"]]
        )

    reporte["revision_manual"] = {
        "fecha": str(date.today()),
        "metodo": (
            "Revision documental asistida por IA "
            "de las respuestas de esta ejecucion"
        ),
        "alcance_citas": "Validacion a nivel documental",
        "prompt_version": "V3",
        "prompt_huella": "cba5fd886541",
        "correccion_factual": calcular_porcentaje(
            resultados, "correccion_factual"
        ),
        "completitud": calcular_porcentaje(
            resultados, "completitud"
        ),
        "citas_respaldadas": calcular_porcentaje(
            resultados, "citas_respaldadas"
        ),
        "abstencion": calcular_porcentaje(
            resultados, "abstencion_correcta"
        )
    }

    RUTA_SALIDA = (
        BASE_DIR
        / "resultados_respuestas_revisadas_projectpulse.json"
    )

    RUTA_SALIDA.write_text(
        json.dumps(
            reporte,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("--- REVISION DE RESPUESTAS PROJECTPULSE ---")

    print("Consultas revisadas:", len(resultados))

    for campo in (
        "correccion_factual",
        "completitud",
        "citas_respaldadas",
        "abstencion"
    ):

        valor = reporte["revision_manual"][campo]

        print(f"{campo}: {valor:.1%}")

    print("\nReporte guardado en:", RUTA_SALIDA.name)


if __name__ == "__main__":
    ejecutar_revision()
