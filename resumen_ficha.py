
from pathlib import Path

from ficha_datos import extraer_datos


RUTA = Path("docs/ficha_diseno_funcional.md")


def lista(elementos):
    return ", ".join(elementos) if elementos else "ninguno"


def resumen(ficha):

    rf = ficha["rf"]
    rnf = ficha["rnf"]
    alcance = ficha["alcance"]
    criterios = ficha["ca"]
    hitos = ficha["hitos"]

    con_criterio = {
        criterio["requisito"]
        for criterio in criterios.values()
    }

    probados = {
        ca
        for hito in hitos.values()
        for ca in hito["criterios"]
    }

    ids_criterios = set(criterios)

    exigidos = alcance["Imprescindible"] + list(rnf)

    print("=== RESUMEN FICHA PROJECTPULSE ===")

    print(f"RF: {len(rf)} | RNF: {len(rnf)}")

    print(
        f"Alcance: imprescindibles "
        f"{len(alcance['Imprescindible'])}, "
        f"deseables {len(alcance['Deseable'])}, "
        f"fuera de alcance "
        f"{len(alcance['Fuera de alcance'])}"
    )

    print(f"Criterios de aceptación: {len(criterios)}")

    print(
        "Imprescindibles y RNF sin criterio:",
        lista([
            requisito
            for requisito in exigidos
            if requisito not in con_criterio
        ])
    )

    total = sum(
        hito["horas"]
        for hito in hitos.values()
    )

    disponibles = ficha["horas_disponibles"]
    margen = ficha["margen"]
    tope = disponibles - margen

    print(
        f"Hitos: {len(hitos)} | "
        f"Horas planificadas: {total:.1f} h "
        f"de {tope:.1f} h posibles"
    )

    print(
        f"Presupuesto: {disponibles:.1f} h "
        f"menos {margen:.1f} h de margen"
    )

    print(
        "Criterios que ningún hito comprueba:",
        lista(sorted(ids_criterios - probados))
    )

    print(
        "Hitos sin criterio:",
        lista([
            identificador
            for identificador, hito in hitos.items()
            if not hito["criterios"]
        ])
    )


if __name__ == "__main__":

    if not RUTA.is_file():
        raise SystemExit(
            f"No existe {RUTA}. "
            "Ejecuta el script desde la raíz del repositorio."
        )

    texto = RUTA.read_text(encoding="utf-8")

    ficha = extraer_datos(texto)

    resumen(ficha)
