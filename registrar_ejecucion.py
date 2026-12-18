"""Genera el registro de evidencia de ejecución de ProjectPulse."""

import datetime
import json
import platform
import re
import subprocess
import sys
from pathlib import Path

import httpx2

import ejecutar_escenarios as ee
from buscar_secretos import ASIGNACION, CLAVE_GOOGLE
from escenarios import ESCENARIOS


REGISTRO = Path("docs/registro_ejecucion.md")
BITACORA = Path("docs/bitacora_ajustes.md")

INICIO = "<!-- AUTO:INICIO -->"
FIN = "<!-- AUTO:FIN -->"


# Declaración de los componentes utilizados.

COMPONENTES = [
    ("API", "real", "FastAPI en Docker"),
    ("Recuperación", "real", "ChromaDB y embeddings de Gemini"),
    ("Modelo", "real", "gemini-3.1-flash-lite"),
    ("Corpus documental", "simulado", "Tres documentos ficticios"),
    ("Datos de compromisos", "simulado", "datos/compromisos.json"),
    ("Trazabilidad", "real", "Registro de eventos, tokens y costos")
]


PARTE_MANUAL = """## Qué se observó

[COMPLETAR]

## Qué no se probó

[COMPLETAR]

## Siguiente paso

[COMPLETAR]
"""

def comando(*args):
    """Ejecuta un comando y recupera su resultado."""

    r = subprocess.run(
        args,
        capture_output=True,
        text=True
    )

    return r.returncode, (r.stdout + r.stderr).strip()


def commit_del_codigo():
    """Identifica la versión del código ejecutado."""

    codigo, hash_corto = comando(
        "git", "rev-parse", "--short", "HEAD"
    )

    if codigo != 0:
        return "sin repositorio git"

    _, cambios = comando(
        "git", "status", "--porcelain",
        "--", ".", f":!{REGISTRO.as_posix()}"
    )

    estado = (
        "con cambios sin confirmar"
        if cambios
        else "sin cambios"
    )

    return f"{hash_corto} ({estado})"


def imagenes():
    """Identifica las imágenes y su estado de ejecución."""

    _, texto = comando(
        "docker", "compose", "ps", "--format", "json"
    )

    filas = [
        json.loads(ln)
        for ln in texto.splitlines()
        if ln
    ]

    return ", ".join(
        f"{f['Image']} ({f['Health'] or f['State']})"
        for f in filas
    )

def pruebas():
    """Ejecuta las pruebas automatizadas y recupera sus cifras."""

    codigo, texto = comando(
        sys.executable,
        "-m",
        "pytest",
        "-q",
        "--import-mode=importlib",
        "-o",
        "pythonpath=src"
    )

    pasan = re.search(r"(\d+) passed", texto)
    fallan = re.search(r"(\d+) failed", texto)

    if codigo != 0:
        raise RuntimeError(
            f"Pytest terminó con código {codigo}"
        )

    return (
        int(pasan.group(1)) if pasan else 0,
        int(fallan.group(1)) if fallan else 0
    )


def iteraciones():
    """Cuenta las iteraciones registradas y conservadas."""

    if not BITACORA.exists():
        return 0, 0

    filas = [
        ln
        for ln in BITACORA.read_text(
            encoding="utf-8"
        ).splitlines()
        if ln.startswith("| ") and ln[2:3].isdigit()
    ]

    conservadas = sum(
        1 for ln in filas
        if "| conservar |" in ln
    )

    return len(filas), conservadas

def zona_automatica():
    """Construye el registro automático de la ejecución."""

    resultados = ee.correr()

    cumplidos = sum(
        1 for r in resultados
        if not r["motivos"]
    )

    pasan, fallan = pruebas()

    hechas, conservadas = iteraciones()

    ahora = datetime.datetime.now(
        datetime.timezone.utc
    )

    lineas = [
        "## Ejecución",
        "",
        "| Campo | Valor |",
        "|---|---|",
        f"| Fecha (UTC) | {ahora:%Y-%m-%d %H:%M:%S} |",
        f"| Commit del código | {commit_del_codigo()} |",
        f"| Python | {platform.python_version()} |",
        f"| Imágenes | {imagenes()} |",
        "",
        "## Componentes",
        "",
        "| Componente | Modo | Detalle |",
        "|---|---|---|"
    ]

    lineas += [
        f"| {c} | {m} | {d} |"
        for c, m, d in COMPONENTES
    ]

    lineas += [
        "",
        "## Resultados",
        "",
        f"- Escenarios: {cumplidos} de {len(resultados)} cumplidos "
        "(por la API).",
        f"- Pruebas automáticas: {pasan} pasan, {fallan} fallan.",
        f"- Ajustes: {hechas} iteraciones, {conservadas} conservadas "
        "(ver docs/bitacora_ajustes.md).",
        "",
        "| Escenario | Categoría | Resultado |",
        "|---|---|---|"
    ]

    for r in resultados:

        veredicto = (
            "pasa"
            if not r["motivos"]
            else "; ".join(r["motivos"])
        )

        lineas.append(
            f"| {r['id']} | {r['categoria']} | {veredicto} |"
        )

    return "\n".join(lineas)

def con_forma_de_secreto(texto):
    """Detecta posibles credenciales en el registro."""

    return bool(
        CLAVE_GOOGLE.search(texto)
        or ASIGNACION.search(texto)
    )


def armar(zona, previo):
    """Actualiza la zona automática y conserva el texto manual."""

    if previo and INICIO in previo and FIN in previo:

        antes, _, resto = previo.partition(INICIO)

        _, _, despues = resto.partition(FIN)

        return f"{antes}{INICIO}\n{zona}\n{FIN}{despues}"

    return (
        "# Registro de ejecución\n\n"
        f"{INICIO}\n{zona}\n{FIN}\n\n"
        f"{PARTE_MANUAL}"
    )

def main():

    # Comprobar disponibilidad de ProjectPulse.

    try:

        respuesta = httpx2.get(
            ee.URL_BASE + "/health",
            timeout=5
        )

        if (
            respuesta.status_code != 200
            or respuesta.json() != {"estado": "ok"}
        ):
            print("La API no está disponible correctamente.")
            return 1

    except (httpx2.HTTPError, ValueError):

        print(
            "La solución no responde: "
            "ejecuta docker compose up -d"
        )

        return 1

    # Generar las evidencias automáticas.

    zona = zona_automatica()

    previo = (
        REGISTRO.read_text(encoding="utf-8")
        if REGISTRO.exists()
        else ""
    )

    texto = armar(zona, previo)

    # Impedir la escritura de posibles secretos.

    if con_forma_de_secreto(texto):

        print(
            "El registro tiene forma de secreto: "
            "no se escribió."
        )

        return 1

    # Guardar el registro.

    REGISTRO.write_text(
        texto,
        encoding="utf-8"
    )

    print(f"Registro escrito en {REGISTRO}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
