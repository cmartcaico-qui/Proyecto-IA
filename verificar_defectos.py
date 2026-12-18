import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


RAIZ = Path(__file__).resolve().parent


# ARCHIVOS AUTORIZADOS PARA LAS MUTACIONES

ARCHIVOS_PRODUCTIVOS = [
    "src/rag_indexer.py",
    "src/logs_rag.py",
    "src/servicio_rag.py",
    "src/registro_prompts.py",
    "src/prevencion_prompt_inyeccion.py",
    "servicio/__init__.py",
    "servicio/esquemas.py",
    "servicio/logica.py",
    "servicio/compromisos.py",
]


def archivos_autorizados():

    archivos = [
        Path(archivo)
        for archivo in ARCHIVOS_PRODUCTIVOS
    ]

    carpeta_pruebas = RAIZ / "tests/parciales"

    archivos.extend(
        archivo.relative_to(RAIZ)
        for archivo in sorted(
            carpeta_pruebas.glob("test_*.py")
        )
    )

    archivos.append(
        Path("tests/parciales/conftest.py")
    )

    for archivo in [
        Path("src/__init__.py"),
        Path("tests/__init__.py"),
        Path("tests/parciales/__init__.py")
    ]:

        if (RAIZ / archivo).is_file():

            archivos.append(archivo)

    return [
        archivo
        for archivo in archivos
        if not (
            archivo.name == "__init__.py"
            and not (RAIZ / archivo).is_file()
        )
    ]


# COPIA TEMPORAL AISLADA

def copiar_archivos_autorizados(copia):

    for archivo in archivos_autorizados():

        origen = RAIZ / archivo

        destino = copia / archivo

        if not origen.resolve().is_relative_to(RAIZ):

            raise ValueError(
                f"Ruta fuera del repositorio: {archivo}"
            )

        if not origen.is_file():

            raise FileNotFoundError(
                f"No existe {archivo}"
            )

        destino.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        shutil.copy2(
            origen,
            destino
        )


# VERIFICACIÓN DE MUTACIONES

def verificar_defecto(
    archivo,
    original,
    mutacion,
    prueba
):

    archivo_origen = (RAIZ / archivo).resolve()

    archivo_prueba = (RAIZ / prueba).resolve()

    # Validar que las rutas pertenezcan al proyecto.

    if not archivo_origen.is_relative_to(RAIZ):

        print("ERROR: Archivo fuera del repositorio")
        return 2

    if not archivo_prueba.is_relative_to(RAIZ):

        print("ERROR: Prueba fuera del repositorio")
        return 2

    archivo = archivo_origen.relative_to(RAIZ)

    prueba = archivo_prueba.relative_to(RAIZ)

    if archivo.as_posix() not in ARCHIVOS_PRODUCTIVOS:

        print("ERROR: Archivo productivo no autorizado")
        return 2

    if (
        prueba.parent != Path("tests/parciales")
        or not prueba.name.startswith("test_")
        or prueba.suffix != ".py"
    ):

        print("ERROR: Archivo de prueba no autorizado")
        return 2

    if not archivo_origen.is_file():

        print(f"ERROR: No existe {archivo}")
        return 2

    if not archivo_prueba.is_file():

        print(f"ERROR: No existe {prueba}")
        return 2

    contenido = archivo_origen.read_text(
        encoding="utf-8"
    )

    if not original or contenido.count(original) != 1:

        print(
            "ERROR: El fragmento original debe "
            "aparecer exactamente una vez"
        )

        return 2

    if original == mutacion:

        print(
            "ERROR: La mutación no introduce ningún cambio"
        )

        return 2

    with tempfile.TemporaryDirectory() as temporal:

        copia = Path(temporal) / "proyecto"

        try:

            copiar_archivos_autorizados(copia)

        except (OSError, ValueError) as error:

            print(f"ERROR: No fue posible copiar: {error}")

            return 2

        archivo_mutado = copia / archivo

        archivo_mutado.write_text(
            contenido.replace(original, mutacion, 1),
            encoding="utf-8"
        )

        reporte = copia / "resultado_mutacion.xml"

        resultado = subprocess.run(
            [
                sys.executable,
                "-X", "utf8",
                "-m", "pytest",
                prueba.as_posix(),
                "-q",
                "--junitxml=resultado_mutacion.xml"
            ],
            cwd=copia,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )

        print(resultado.stdout)

        if resultado.stderr:

            print(resultado.stderr)

        if not reporte.is_file():

            print(
                "ERROR: No se generó el reporte de pruebas"
            )

            return 2

        try:

            raiz_xml = ET.parse(reporte).getroot()

            fallos = len(
                raiz_xml.findall(".//failure")
            )

            errores = len(
                raiz_xml.findall(".//error")
            )

            casos = len(
                raiz_xml.findall(".//testcase")
            )

            omitidas = len(
                raiz_xml.findall(".//skipped")
            )

        except (ET.ParseError, OSError):

            print(
                "ERROR: No fue posible leer el reporte XML"
            )

            return 2

        print(f"Pruebas registradas: {casos}")
        print(f"Fallos: {fallos}")
        print(f"Errores: {errores}")
        print(f"Omitidas: {omitidas}")

        if errores > 0 or casos == 0:

            print("ERROR: Ejecución de pruebas inválida")

            return 2

        if resultado.returncode == 1 and fallos > 0:

            print(
                "DETECTADO: Las pruebas fallaron "
                "con la mutación"
            )

            return 0

        if (
            resultado.returncode == 0
            and fallos == 0
            and omitidas < casos
        ):

            print(
                "NO DETECTADO: Las pruebas superaron "
                "la mutación"
            )

            return 1

        print(
            "ERROR: No fue posible completar las pruebas"
        )

        return 2


if __name__ == "__main__":

    if len(sys.argv) != 5:

        print(
            "Uso: python verificar_defectos.py "
            "archivo original mutacion prueba"
        )

        sys.exit(2)

    sys.exit(
        verificar_defecto(*sys.argv[1:])
    )
