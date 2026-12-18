import re
import subprocess
import sys
from pathlib import Path


PLAN = Path("docs/pruebas_parciales.md")

COLUMNAS = [
    "Componente",
    "Entrada",
    "Salida",
    "Doble",
    "Archivo",
    "Defecto introducido",
    "Detectado",
]

MINIMO_COMPONENTES = 4
MINIMO_PRUEBAS = 3

PROHIBIDO = {
    r"^\s*(?:import|from)\s+(?:httpx|requests|socket|urllib|subprocess)\b":
        "usa red o procesos",

    r"^\s*(?:import|from)\s+docker\b":
        "usa Docker",

    r"\bTestClient\b":
        "usa el cliente HTTP de FastAPI",

    r"\bservicio\.main\b|from servicio import .*\bmain\b":
        "importa la aplicacion",

    r"^\s*(?:import|from)\s+main\b":
        "importa la aplicacion",

    r"\bos\.environ\b|\bos\.getenv\b|dotenv":
        "lee el entorno real (usa monkeypatch)",
}


# Lectura del plan

def filas_del_plan():
    if not PLAN.exists():
        return None

    filas = []

    for linea in PLAN.read_text(
        encoding="utf-8"
    ).splitlines():

        if not linea.startswith("|"):
            continue

        celdas = [
            c.strip()
            for c in linea.strip().strip("|").split("|")
        ]

        if celdas[0] == "Componente":
            continue

        if set(celdas[0]) <= set("-: "):
            continue

        if len(celdas) == len(COLUMNAS):
            filas.append(dict(zip(COLUMNAS, celdas)))

    return filas


# PAR-1: Plan completo

def plan_completo():
    filas = filas_del_plan()

    if filas is None:
        return False, f"no existe {PLAN}"

    if len(filas) < MINIMO_COMPONENTES:
        return False, (
            f"hay {len(filas)} componentes y se piden "
            f"{MINIMO_COMPONENTES}"
        )

    problemas = []

    for fila in filas:
        vacias = [
            c for c in COLUMNAS[:5] if not fila[c]
        ]

        if vacias:
            problemas.append(
                f"{fila['Componente']}: vacio {vacias}"
            )

        elif not Path(fila["Archivo"]).is_file():
            problemas.append(
                f"{fila['Componente']}: "
                f"no existe {fila['Archivo']}"
            )

    if problemas:
        return False, "; ".join(problemas)

    return True, (
        f"{len(filas)} componentes con sus archivos"
    )


def archivos_del_plan():
    return [
        Path(fila["Archivo"])
        for fila in (filas_del_plan() or [])
    ]


# PAR-2: Pruebas suficientes

def pruebas_suficientes():
    archivos = archivos_del_plan()

    if not archivos:
        return False, "el plan no tiene archivos"

    problemas = []

    for archivo in archivos:

        if not archivo.is_file():
            problemas.append(f"no existe {archivo}")
            continue

        texto = archivo.read_text(encoding="utf-8")

        pruebas = re.findall(
            r"^def (test_\w+)",
            texto,
            re.MULTILINE
        )

        if len(pruebas) < MINIMO_PRUEBAS:
            problemas.append(
                f"{archivo.name}: "
                f"{len(pruebas)} prueba(s)"
            )

        elif not any(
            p.startswith("test_contrato")
            for p in pruebas
        ):
            problemas.append(
                f"{archivo.name}: sin test_contrato"
            )

    if problemas:
        return False, "; ".join(problemas)

    return True, (
        f"{len(archivos)} archivos con 3+ pruebas y contrato"
    )


# PAR-3: Aislamiento

def pruebas_aisladas():
    archivos = archivos_del_plan()

    if not archivos:
        return False, "el plan no tiene archivos"

    problemas = []

    for archivo in archivos:

        if not archivo.is_file():
            problemas.append(f"no existe {archivo}")
            continue

        lineas = archivo.read_text(
            encoding="utf-8"
        ).splitlines()

        for numero, linea in enumerate(lineas, 1):

            for patron, motivo in PROHIBIDO.items():

                if re.search(patron, linea):
                    problemas.append(
                        f"{archivo.name}:{numero} {motivo}"
                    )

    if problemas:
        return False, "; ".join(problemas)

    return True, (
        "sin patrones prohibidos de red, "
        "Docker o entorno real"
    )


# PAR-4: Ejecucion exitosa

def pruebas_pasan():
    archivos = archivos_del_plan()

    if not archivos:
        return False, "el plan no tiene archivos"

    problemas = []
    total = 0

    for archivo in archivos:

        if not archivo.is_file():
            problemas.append(f"no existe {archivo}")
            continue

        resultado = subprocess.run(
            [
                sys.executable,
                "-X", "utf8",
                "-m", "pytest",
                str(archivo),
                "-q",
                "--tb=no"
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )

        resumen = (
            resultado.stdout.strip().splitlines() or [""]
        )[-1]

        pasan = re.search(r"(\d+) passed", resumen)

        total += int(pasan.group(1)) if pasan else 0

        if resultado.returncode != 0:
            problemas.append(
                f"{archivo.name}: {resumen}"
            )

    if problemas:
        return False, "; ".join(problemas)

    return True, f"pasan {total} pruebas"


# PAR-5: Defectos detectados

def defectos_detectados():
    filas = filas_del_plan() or []

    if not filas:
        return False, "el plan no tiene filas"

    problemas = []

    for fila in filas:

        if not fila["Defecto introducido"]:
            problemas.append(
                f"{fila['Componente']}: sin defecto anotado"
            )

        elif fila["Detectado"].lower() not in ("si", "sí"):
            problemas.append(
                f"{fila['Componente']}: "
                f"Detectado = {fila['Detectado']!r}"
            )

    if problemas:
        return False, "; ".join(problemas)

    return True, f"{len(filas)} defectos detectados"


# Registro de comprobaciones

COMPROBACIONES = [
    (
        "PAR-1",
        "plan con sus componentes y archivos",
        plan_completo
    ),
    (
        "PAR-2",
        "3+ pruebas y una de contrato",
        pruebas_suficientes
    ),
    (
        "PAR-3",
        "pruebas aisladas",
        pruebas_aisladas
    ),
    (
        "PAR-4",
        "las pruebas pasan",
        pruebas_pasan
    ),
    (
        "PAR-5",
        "cada defecto fue detectado",
        defectos_detectados
    ),
]


def ejecutar():
    cumplidas = 0

    for identificador, descripcion, prueba in COMPROBACIONES:

        try:
            ok, evidencia = prueba()

        except Exception as error:
            ok = False
            evidencia = f"error: {error!r}"

        estado = "PASA " if ok else "FALLA"

        print(
            f"{estado} {identificador} "
            f"{descripcion} -> {evidencia}"
        )

        cumplidas += 1 if ok else 0

    total = len(COMPROBACIONES)

    print(
        f"\n{cumplidas} de {total} comprobaciones cumplidas"
    )

    return cumplidas == total


if __name__ == "__main__":
    sys.exit(0 if ejecutar() else 1)
