
import re
import sys
from pathlib import Path

from ficha_datos import extraer_datos
from verificar_ficha import verificar, leer_secciones


RUTA = Path("docs/ficha_diseno_funcional.md")
REVISION = Path("docs/revision_alcance.md")

MIN_HITOS = 3
MAX_HITOS = 6


def verificar_pendientes(texto):
    errores = []
    secciones = leer_secciones(texto)

    for numero in (4, 5):
        contenido = secciones.get(numero, ("", ""))[1]

        if (
            not contenido
            or "[PENDIENTE" in contenido
            or "[COMPLETAR" in contenido
        ):
            errores.append(
                f"La sección {numero} todavía está incompleta"
            )

    return errores


def verificar_criterios(ficha, texto):
    errores, avisos = [], []

    existentes = set(ficha["rf"]) | set(ficha["rnf"])
    criterios = ficha["ca"]

    if not criterios:
        errores.append(
            "La sección 4 no tiene criterios de aceptación"
        )

    seccion = leer_secciones(texto)[4][1]

    escritos = len(
        re.findall(r"(?m)^- CA", seccion)
    )

    if escritos != len(criterios):
        errores.append(
            "Existen criterios duplicados o con formato incorrecto"
        )

    cubiertos = set()

    for identificador, criterio in criterios.items():

        requisito = criterio["requisito"]

        if requisito not in existentes:
            errores.append(
                f"{identificador} cubre {requisito}, "
                "que no existe"
            )

        cubiertos.add(requisito)

        if not re.search(r'\d|"', criterio["descripcion"]):
            avisos.append(
                f"{identificador} podría ser más concreto"
            )

    exigidos = (
        ficha["alcance"]["Imprescindible"]
        + list(ficha["rnf"])
    )

    for requisito in exigidos:
        if requisito not in cubiertos:
            errores.append(
                f"{requisito} no tiene criterio de aceptación"
            )

    return errores, avisos


def verificar_plan(ficha, texto):
    errores = []

    hitos = ficha["hitos"]
    ids_ca = set(ficha["ca"])
    existentes = set(ficha["rf"]) | set(ficha["rnf"])

    seccion = leer_secciones(texto)[5][1]

    escritos = len(
        re.findall(r"(?m)^- H\d", seccion)
    )

    if escritos != len(hitos):
        errores.append(
            "Existen hitos duplicados o con formato incorrecto"
        )

    if not MIN_HITOS <= len(hitos) <= MAX_HITOS:
        errores.append(
            f"Hay {len(hitos)} hitos y se requieren "
            f"entre {MIN_HITOS} y {MAX_HITOS}"
        )

    disponibles = ficha["horas_disponibles"]
    margen = ficha["margen"]

    total = sum(
        hito["horas"]
        for hito in hitos.values()
    )

    tope = disponibles - margen

    if not re.search(
        r"(?m)^Horas disponibles:[ \t]*\d+(?:\.\d+)?[ \t]*h",
        seccion
    ):
        errores.append("Faltan las horas disponibles")

    if not re.search(
        r"(?m)^Margen de imprevistos:[ \t]*\d+(?:\.\d+)?[ \t]*h",
        seccion
    ):
        errores.append("Falta el margen de imprevistos")

    if disponibles <= 0 or margen < 0 or margen >= disponibles:
        errores.append("Presupuesto de horas inválido")

    if total > tope:
        errores.append(
            f"Los hitos suman {total:.1f} h "
            f"y el máximo disponible es {tope:.1f} h"
        )

    cubiertos = set()
    probados = set()

    for identificador, hito in hitos.items():

        requisitos = hito["requisitos"]
        criterios = hito["criterios"]

        if hito["horas"] <= 0:
            errores.append(
                f"{identificador} tiene una duración inválida"
            )

        if not re.search(
            r"Cubre:[ \t]*.+?Se comprueba con:[ \t]*.+",
            hito["descripcion"]
        ):
            errores.append(
                f"{identificador} no respeta el formato requerido"
            )

        if not requisitos:
            errores.append(
                f"{identificador} no indica qué requisitos cubre"
            )

        if not criterios:
            errores.append(
                f"{identificador} no tiene criterios de aceptación"
            )

        for requisito in requisitos:
            if requisito not in existentes:
                errores.append(
                    f"{identificador} cubre {requisito}, "
                    "que no existe"
                )

        for criterio in criterios:
            if criterio not in ids_ca:
                errores.append(
                    f"{identificador} utiliza {criterio}, "
                    "que no existe"
                )

        cubiertos.update(requisitos)
        probados.update(criterios)

    for requisito in ficha["alcance"]["Imprescindible"]:
        if requisito not in cubiertos:
            errores.append(
                f"{requisito} no tiene un hito asociado"
            )

    for criterio in sorted(ids_ca - probados):
        errores.append(
            f"{criterio} no lo comprueba ningún hito"
        )

    return errores


def verificar_revision(ruta=REVISION):

    if not ruta.is_file():
        return [
            f"Falta {ruta}: registra la revisión del alcance"
        ]

    texto = ruta.read_text(encoding="utf-8")

    hallazgos = re.findall(
        r"(?m)^- Hallazgo \d+(?: \([^\n]+\))?: .+$",
        texto
    )

    decisiones = re.findall(
        r"(?m)^  Decisión: (?:aceptado|rechazado|aplazado)\b",
        texto
    )

    errores = []

    if len(hallazgos) < 2:
        errores.append(
            f"Hay {len(hallazgos)} hallazgos "
            "y se requieren al menos 2"
        )

    if len(decisiones) != len(hallazgos):
        errores.append(
            "Cada hallazgo necesita su línea Decisión:"
        )

    for coincidencia in re.finditer(
        r"(?m)^- Hallazgo \d+(?: \([^\n]+\))?: .+$",
        texto
    ):
        siguiente = texto[coincidencia.end():].splitlines()

        if len(siguiente) < 2 or not re.match(
            r"^  Decisión: (aceptado|rechazado|aplazado)\b",
            siguiente[1]
        ):
            errores.append(
                "Falta una decisión inmediatamente después "
                "de un hallazgo"
            )

    return errores


if __name__ == "__main__":

    if not RUTA.is_file():
        sys.exit(
            f"No existe {RUTA}. "
            "Ejecuta desde la raíz del repositorio."
        )

    texto = RUTA.read_text(encoding="utf-8")

    errores, avisos = verificar(texto)

    if not errores:
        errores = verificar_pendientes(texto)

    if not errores:

        ficha = extraer_datos(texto)

        errores_ca, avisos_ca = verificar_criterios(
            ficha, texto
        )

        errores.extend(errores_ca)
        avisos.extend(avisos_ca)

        errores.extend(
            verificar_plan(ficha, texto)
        )

    if not errores:
        errores = verificar_revision()

    for aviso in avisos:
        print("AVISO:", aviso)

    for error in errores:
        print("ERROR:", error)

    if errores:
        print(f"\n{len(errores)} problema(s) por resolver")
        sys.exit(1)

    print(
        "Ficha verificada: "
        "las cinco secciones son coherentes"
    )
