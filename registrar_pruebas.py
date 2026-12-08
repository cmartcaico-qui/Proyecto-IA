import json
import sys
from datetime import datetime
from pathlib import Path

import httpx2

from casos import CASOS, ejecutar_caso


RUTA = Path("docs/registro_pruebas.md")

ESTADOS_OBLIGATORIOS = (404, 405, 422)

COLUMNAS = (
    "Caso",
    "Descripción",
    "Petición",
    "Esperado",
    "Obtenido",
    "Resultado"
)


def verificar_cobertura(casos):

    errores = []

    validos = [
        c for c in casos
        if c["id"].startswith("V-")
    ]

    invalidos = [
        c for c in casos
        if c["id"].startswith("I-")
    ]

    if len(validos) < 3:
        errores.append(
            f"Hay {len(validos)} casos válidos; se requieren 3."
        )

    if len(invalidos) < 5:
        errores.append(
            f"Hay {len(invalidos)} casos inválidos; se requieren 5."
        )

    esperados = {
        c["estado"] for c in invalidos
    }

    for estado in ESTADOS_OBLIGATORIOS:

        if estado not in esperados:
            errores.append(
                f"Ningún caso inválido espera HTTP {estado}."
            )

    return errores


def describir(caso):

    cuerpo = caso.get("contenido")

    if cuerpo is None and "json" in caso:

        cuerpo = json.dumps(
            caso["json"],
            ensure_ascii=False
        )

    texto = f"{caso['metodo']} {caso['ruta']}"

    if cuerpo:

        corto = (
            cuerpo
            if len(cuerpo) <= 80
            else cuerpo[:80] + "..."
        )

        texto += f" {corto}"

    return texto.replace("|", "/")


def registrar(base_url):

    filas = []

    with httpx2.Client(
        base_url=base_url,
        timeout=60.0
    ) as cliente:

        for caso in CASOS:

            try:

                ok, estado, _ = ejecutar_caso(
                    cliente,
                    caso
                )

            except httpx2.RequestError as exc:

                ok = False
                estado = type(exc).__name__

            filas.append((caso, ok, estado))

            print(
                f"{caso['id']} | "
                f"{'PASA' if ok else 'FALLA'}"
            )

    cumplidos = sum(
        1 for _, ok, _ in filas if ok
    )

    lineas = [
        "# Registro de pruebas de la API ProjectPulse",
        "",
        "CORE - Bloque 36",
        "",
        f"Fecha: {datetime.now():%Y-%m-%d %H:%M:%S}",
        "",
        f"Servicio probado: {base_url}",
        "",
        "Cliente HTTP: httpx2",
        "",
        f"Resultado: {cumplidos} de {len(filas)} casos cumplidos",
        "",
        "| " + " | ".join(COLUMNAS) + " |",
        "|" + "---|" * len(COLUMNAS)
    ]

    for caso, ok, estado in filas:

        veredicto = "PASA" if ok else "FALLA"

        lineas.append(
            f"| {caso['id']} "
            f"| {caso['descripcion']} "
            f"| {describir(caso)} "
            f"| {caso['estado']} "
            f"| {estado} "
            f"| {veredicto} |"
        )

    RUTA.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    RUTA.write_text(
        "\n".join(lineas) + "\n",
        encoding="utf-8"
    )

    return cumplidos, len(filas)


if __name__ == "__main__":

    base = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "http://127.0.0.1:8000"
    )

    errores = verificar_cobertura(CASOS)

    if errores:

        for error in errores:
            print("ERROR:", error)

        sys.exit(1)

    print("Cobertura mínima verificada.\n")

    cumplidos, total = registrar(base)

    print(
        f"\nRegistro escrito en {RUTA}: "
        f"{cumplidos} de {total} casos"
    )

    sys.exit(
        0 if cumplidos == total else 1
    )