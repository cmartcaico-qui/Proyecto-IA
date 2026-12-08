
import re

from verificar_ficha import leer_secciones


def extraer_datos(texto):

    secciones = leer_secciones(texto)

    requerimientos = secciones[2][1]
    criterios = secciones[4][1]
    plan = secciones[5][1]

    rf = dict(
        re.findall(
            r"(?m)^- (RF-\d{2}): (.+)$",
            requerimientos
        )
    )

    rnf = dict(
        re.findall(
            r"(?m)^- (RNF-\d{2}): (.+)$",
            requerimientos
        )
    )

    alcance = {}

    for categoria in (
        "Imprescindible",
        "Deseable",
        "Fuera de alcance"
    ):

        coincidencia = re.search(
            rf"(?m)^{categoria}:[ \t]*(.*)$",
            requerimientos
        )

        alcance[categoria] = (
            re.findall(
                r"RF-\d{2}",
                coincidencia.group(1)
            )
            if coincidencia else []
        )

    ca = {}

    for identificador, requisito, descripcion in re.findall(
        r"(?m)^- (CA-\d{2}) \((R(?:N)?F-\d{2})\): (.+)$",
        criterios
    ):

        ca[identificador] = {
            "requisito": requisito,
            "descripcion": descripcion
        }

    hitos = {}

    for identificador, horas, descripcion in re.findall(
        r"(?m)^- (H\d+) \(([\d.]+) h\): (.+)$",
        plan
    ):

        hitos[identificador] = {
            "horas": float(horas),
            "descripcion": descripcion,
            "requisitos": re.findall(
                r"R(?:N)?F-\d{2}",
                descripcion
            ),
            "criterios": re.findall(
                r"CA-\d{2}",
                descripcion
            )
        }

    disponibles = re.search(
        r"Horas disponibles:\s*([\d.]+)\s*h",
        plan
    )

    margen = re.search(
        r"Margen de imprevistos:\s*([\d.]+)\s*h",
        plan
    )

    return {
        "rf": rf,
        "rnf": rnf,
        "alcance": alcance,
        "ca": ca,
        "hitos": hitos,
        "horas_disponibles": (
            float(disponibles.group(1))
            if disponibles else 0
        ),
        "margen": (
            float(margen.group(1))
            if margen else 0
        )
    }
