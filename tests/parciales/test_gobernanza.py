import pytest

from registro_prompts import RegistroDePrompts


# DATOS CONTROLADOS

NOMBRE_PROMPT = "prompt_prueba"

TEXTO_V1 = "Responde utilizando evidencia documental."

TEXTO_V2 = (
    "Responde utilizando evidencia documental "
    "y rechaza referencias inexistentes."
)

AUTOR = "Autor de prueba"

REVISOR = "Revisor de prueba"


@pytest.fixture
def registro(tmp_path):

    archivo = tmp_path / "registro_prueba.json"

    return RegistroDePrompts(ruta=archivo)


def registrar_version(
    registro,
    texto=TEXTO_V1,
    nombre=NOMBRE_PROMPT
):

    registro.registrar(
        nombre=nombre,
        texto=texto,
        autor=AUTOR,
        nota="Version de prueba"
    )

    return registro.ultima(nombre)


def aprobar_version(registro, version):

    registro.revisar_version(
        version["nombre"],
        version["huella"],
        True,
        REVISOR
    )


def rechazar_version(registro, version):

    registro.revisar_version(
        version["nombre"],
        version["huella"],
        False,
        REVISOR
    )


# PRUEBAS DE CONTRATO

def test_contrato_version_registrada(registro):

    version = registrar_version(registro)

    assert isinstance(version, dict)

    campos_requeridos = {
        "nombre",
        "texto",
        "huella",
        "autor",
        "fecha",
        "nota",
        "estado",
        "aprobado_por",
        "fecha_revision"
    }

    assert campos_requeridos.issubset(version)

    for campo in [
        "nombre",
        "texto",
        "huella",
        "autor",
        "fecha",
        "nota",
        "estado"
    ]:

        assert isinstance(version[campo], str)

    assert len(version["huella"]) == 12

    assert version["estado"] == "pendiente"

    assert version["aprobado_por"] is None

    assert version["fecha_revision"] is None


def test_contrato_version_aprobada(registro):

    assert registro.ultima_aprobada(
        NOMBRE_PROMPT
    ) is None

    version = registrar_version(registro)

    assert registro.ultima_aprobada(
        NOMBRE_PROMPT
    ) is None

    aprobar_version(registro, version)

    resultado = registro.ultima_aprobada(
        NOMBRE_PROMPT
    )

    assert isinstance(resultado, dict)

    assert resultado["estado"] == "aprobado"

    assert isinstance(
        resultado["texto"], str
    )

    assert isinstance(
        resultado["huella"], str
    )

    assert isinstance(
        resultado["aprobado_por"], str
    )

    assert isinstance(
        resultado["fecha_revision"], str
    )


# REGISTRO Y REVISIÓN

def test_registro_inicial_vacio(registro):

    assert registro.cargar() == []

    assert registro.ultima(
        NOMBRE_PROMPT
    ) is None

    assert registro.ultima_aprobada(
        NOMBRE_PROMPT
    ) is None


def test_nueva_version_pendiente(registro):

    version = registrar_version(registro)

    assert version["estado"] == "pendiente"

    assert version["texto"] == TEXTO_V1

    assert registro.ultima_aprobada(
        NOMBRE_PROMPT
    ) is None


def test_aprobar_version(registro):

    version = registrar_version(registro)

    aprobar_version(registro, version)

    resultado = registro.ultima_aprobada(
        NOMBRE_PROMPT
    )

    assert resultado["estado"] == "aprobado"

    assert resultado["huella"] == version["huella"]

    assert resultado["aprobado_por"] == REVISOR


def test_rechazar_version(registro):

    version = registrar_version(registro)

    rechazar_version(registro, version)

    resultado = registro.ultima(
        NOMBRE_PROMPT
    )

    assert resultado["estado"] == "rechazado"

    assert resultado["aprobado_por"] is None

    assert registro.ultima_aprobada(
        NOMBRE_PROMPT
    ) is None


# SELECCIÓN DE VERSIONES AUTORIZADAS

def test_pendiente_no_reemplaza_aprobada(registro):

    version_1 = registrar_version(
        registro,
        TEXTO_V1
    )

    aprobar_version(registro, version_1)

    registrar_version(
        registro,
        TEXTO_V2
    )

    resultado = registro.ultima_aprobada(
        NOMBRE_PROMPT
    )

    assert resultado["texto"] == TEXTO_V1

    assert resultado["huella"] == version_1["huella"]


def test_rechazada_no_reemplaza_aprobada(registro):

    version_1 = registrar_version(
        registro,
        TEXTO_V1
    )

    aprobar_version(registro, version_1)

    version_2 = registrar_version(
        registro,
        TEXTO_V2
    )

    rechazar_version(registro, version_2)

    resultado = registro.ultima_aprobada(
        NOMBRE_PROMPT
    )

    assert resultado["texto"] == TEXTO_V1

    assert resultado["huella"] == version_1["huella"]


def test_seleccionar_ultima_aprobada(registro):

    version_1 = registrar_version(
        registro,
        TEXTO_V1
    )

    aprobar_version(registro, version_1)

    version_2 = registrar_version(
        registro,
        TEXTO_V2
    )

    aprobar_version(registro, version_2)

    resultado = registro.ultima_aprobada(
        NOMBRE_PROMPT
    )

    assert resultado["texto"] == TEXTO_V2

    assert resultado["huella"] == version_2["huella"]


def test_independencia_entre_prompts(registro):

    version_a = registrar_version(
        registro,
        TEXTO_V1,
        "prompt_a"
    )

    version_b = registrar_version(
        registro,
        TEXTO_V2,
        "prompt_b"
    )

    aprobar_version(registro, version_a)

    aprobar_version(registro, version_b)

    resultado_a = registro.ultima_aprobada(
        "prompt_a"
    )

    resultado_b = registro.ultima_aprobada(
        "prompt_b"
    )

    assert resultado_a["texto"] == TEXTO_V1

    assert resultado_b["texto"] == TEXTO_V2

    assert resultado_a["nombre"] == "prompt_a"

    assert resultado_b["nombre"] == "prompt_b"


# PERSISTENCIA Y VERSIONADO

def test_persistencia_registro(tmp_path):

    archivo = tmp_path / "persistencia.json"

    primer_registro = RegistroDePrompts(
        ruta=archivo
    )

    version = registrar_version(
        primer_registro
    )

    aprobar_version(
        primer_registro,
        version
    )

    segundo_registro = RegistroDePrompts(
        ruta=archivo
    )

    resultado = segundo_registro.ultima_aprobada(
        NOMBRE_PROMPT
    )

    assert archivo.exists()

    assert resultado["huella"] == version["huella"]

    assert resultado["texto"] == TEXTO_V1

    assert resultado["estado"] == "aprobado"


def test_no_duplicar_versiones(registro):

    registrar_version(registro, TEXTO_V1)

    registrar_version(registro, TEXTO_V1)

    assert len(registro.cargar()) == 1


def test_cambio_texto_genera_nueva_huella(registro):

    version_1 = registrar_version(
        registro,
        TEXTO_V1
    )

    version_2 = registrar_version(
        registro,
        TEXTO_V2
    )

    assert version_1["huella"] != version_2["huella"]

    assert len(registro.cargar()) == 2
