from servicio_rag import validar_citas

from registro_prompts import RegistroDePrompts

# PRUEBAS DE CITACIÓN

def test_cita_valida():

    citas = {
        1: "acta_reunion_01.txt"
    }

    respuesta = "El informe fue entregado [1]."

    validas, invalidas = validar_citas(
        respuesta,
        citas
    )

    assert validas == citas
    assert invalidas == []


def test_cita_inexistente():

    citas = {
        1: "acta_reunion_01.txt"
    }

    respuesta = "El informe fue entregado [8]."

    validas, invalidas = validar_citas(
        respuesta,
        citas
    )

    assert validas == {}
    assert invalidas == [8]


def test_respuesta_sin_citas():

    citas = {
        1: "acta_reunion_01.txt"
    }

    respuesta = "El informe fue entregado."

    validas, invalidas = validar_citas(
        respuesta,
        citas
    )

    assert validas == {}
    assert invalidas == []


def test_citas_duplicadas():

    citas = {
        1: "acta_reunion_01.txt"
    }

    respuesta = (
        "El informe fue entregado [1]. "
        "El compromiso fue completado [1]."
    )

    validas, invalidas = validar_citas(
        respuesta,
        citas
    )

    assert len(validas) == 1
    assert invalidas == []


def test_citas_mixtas():

    citas = {
        1: "acta_reunion_01.txt"
    }

    respuesta = "El informe fue entregado [1], [9]."

    validas, invalidas = validar_citas(
        respuesta,
        citas
    )

    assert validas == citas
    assert invalidas == [9]


# PRUEBAS DE GOBERNANZA

def test_version_pendiente(tmp_path):

    registro = RegistroDePrompts(
        tmp_path / "registro_prueba.json"
    )

    version = registro.registrar(
        "prompt_prueba",
        "Prompt de prueba",
        "Equipo ProjectPulse",
        "Version de prueba"
    )

    assert version["estado"] == "pendiente"

    assert registro.ultima_aprobada(
        "prompt_prueba"
    ) is None


def test_version_aprobada(tmp_path):

    registro = RegistroDePrompts(
        tmp_path / "registro_prueba.json"
    )

    version = registro.registrar(
        "prompt_prueba",
        "Prompt de prueba",
        "Equipo ProjectPulse",
        "Version de prueba"
    )

    registro.revisar_version(
        nombre="prompt_prueba",
        huella=version["huella"],
        aprobar=True,
        revisor="Revisor de prueba"
    )

    activa = registro.ultima_aprobada(
        "prompt_prueba"
    )

    assert activa["estado"] == "aprobado"
    assert activa["huella"] == version["huella"]


def test_version_rechazada_no_se_activa(tmp_path):

    registro = RegistroDePrompts(
        tmp_path / "registro_prueba.json"
    )

    v1 = registro.registrar(
        "prompt_prueba",
        "No inventes información.",
        "Equipo ProjectPulse",
        "V1"
    )

    registro.revisar_version(
        "prompt_prueba",
        v1["huella"],
        True,
        "Revisor de prueba"
    )

    v2 = registro.registrar(
        "prompt_prueba",
        "Inventa información.",
        "Equipo ProjectPulse",
        "V2"
    )

    registro.revisar_version(
        "prompt_prueba",
        v2["huella"],
        False,
        "Revisor de prueba"
    )

    activa = registro.ultima_aprobada(
        "prompt_prueba"
    )

    assert activa["huella"] == v1["huella"]
    assert v2["estado"] == "rechazado"


def test_persistencia_versiones(tmp_path):

    ruta = tmp_path / "registro_prueba.json"

    registro = RegistroDePrompts(ruta)

    version = registro.registrar(
        "prompt_prueba",
        "Prompt de prueba",
        "Equipo ProjectPulse",
        "V1"
    )

    nuevo_registro = RegistroDePrompts(ruta)

    assert len(nuevo_registro.versiones) == 1

    assert (
        nuevo_registro.versiones[0]["huella"]
        == version["huella"]
    )
