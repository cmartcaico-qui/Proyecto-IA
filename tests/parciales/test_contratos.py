from datetime import date

import pytest
from pydantic import ValidationError

from servicio.esquemas import (
    Consulta,
    Respuesta,
    Compromiso,
    EstadoServicio,
    ErrorValidacion
)


# DATOS CONTROLADOS

def crear_compromiso_valido():

    return {
        "id": "COMP-001",
        "proyecto": "Programa de prueba",
        "compromiso": "Entregar informe de avance",
        "responsable": "Equipo de prueba",
        "fecha_limite": "2026-12-20",
        "estado": "pendiente",
        "fuentes": ["acta_prueba.txt"],
        "alerta": "por_vencer"
    }


# PRUEBAS DE CONTRATO

def test_contrato_consulta():

    consulta = Consulta(
        pregunta="¿Cuáles son los compromisos?"
    )

    resultado = consulta.model_dump()

    assert isinstance(resultado, dict)
    assert set(resultado) == {"pregunta"}
    assert isinstance(resultado["pregunta"], str)


def test_contrato_respuesta():

    for fuentes in [["acta_prueba.txt"], []]:

        respuesta = Respuesta(
            respuesta="Respuesta de prueba.",
            fuentes=fuentes
        )

        resultado = respuesta.model_dump()

        assert set(resultado) == {
            "respuesta",
            "fuentes"
        }

        assert isinstance(resultado["respuesta"], str)
        assert isinstance(resultado["fuentes"], list)

        assert all(
            isinstance(fuente, str)
            for fuente in resultado["fuentes"]
        )


def test_contrato_compromiso():

    compromiso = Compromiso(
        **crear_compromiso_valido()
    )

    resultado = compromiso.model_dump()

    assert set(resultado) == {
        "id",
        "proyecto",
        "compromiso",
        "responsable",
        "fecha_limite",
        "estado",
        "fuentes",
        "alerta"
    }

    assert isinstance(resultado["id"], str)
    assert isinstance(resultado["fecha_limite"], date)
    assert isinstance(resultado["fuentes"], list)


# VALIDACIÓN DE CONSULTAS

def test_consulta_elimina_espacios():

    consulta = Consulta(
        pregunta="  Consultar compromisos  "
    )

    assert consulta.pregunta == "Consultar compromisos"


def test_consulta_longitud_minima():

    consulta = Consulta(pregunta="abc")

    assert len(consulta.pregunta) == 3


def test_consulta_longitud_maxima():

    consulta = Consulta(pregunta="a" * 500)

    assert len(consulta.pregunta) == 500


@pytest.mark.parametrize(
    "pregunta",
    [
        "",
        "   ",
        "ab",
        "a" * 501,
        123,
        None
    ]
)
def test_consulta_invalida(pregunta):

    with pytest.raises(ValidationError):

        Consulta(pregunta=pregunta)


def test_consulta_sin_pregunta():

    with pytest.raises(ValidationError):

        Consulta()


# VALIDACIÓN DE RESPUESTAS

def test_respuesta_fuentes_invalidas():

    with pytest.raises(ValidationError):

        Respuesta(
            respuesta="Respuesta de prueba",
            fuentes="acta_prueba.txt"
        )


def test_respuesta_sin_fuentes():

    with pytest.raises(ValidationError):

        Respuesta(
            respuesta="Respuesta de prueba"
        )


# VALIDACIÓN DE COMPROMISOS

def test_compromiso_estado_invalido():

    datos = crear_compromiso_valido()

    datos["estado"] = "desconocido"

    with pytest.raises(ValidationError):

        Compromiso(**datos)


def test_compromiso_alerta_invalida():

    datos = crear_compromiso_valido()

    datos["alerta"] = "desconocida"

    with pytest.raises(ValidationError):

        Compromiso(**datos)


def test_compromiso_campos_nulos_permitidos():

    datos = crear_compromiso_valido()

    datos["responsable"] = None
    datos["fecha_limite"] = None
    datos["alerta"] = "sin_plazo"

    compromiso = Compromiso(**datos)

    assert compromiso.responsable is None
    assert compromiso.fecha_limite is None
    assert compromiso.alerta == "sin_plazo"


# VALIDACIÓN DEL ESTADO DEL SERVICIO

def test_estado_servicio_valido():

    estado = EstadoServicio(estado="ok")

    assert estado.model_dump() == {
        "estado": "ok"
    }


def test_estado_servicio_invalido():

    with pytest.raises(ValidationError):

        EstadoServicio(estado="desconocido")


# CONTRATO DE ERRORES

def test_contrato_error_validacion():

    error = ErrorValidacion(
        codigo="entrada_invalida",
        mensaje="Datos incompatibles",
        campos=[
            {
                "campo": "pregunta",
                "problema": "Campo obligatorio"
            }
        ]
    )

    resultado = error.model_dump()

    assert set(resultado) == {
        "codigo",
        "mensaje",
        "campos"
    }

    assert isinstance(resultado["codigo"], str)
    assert isinstance(resultado["mensaje"], str)
    assert isinstance(resultado["campos"], list)

    assert set(resultado["campos"][0]) == {
        "campo",
        "problema"
    }

    assert isinstance(
        resultado["campos"][0]["campo"], str
    )

    assert isinstance(
        resultado["campos"][0]["problema"], str
    )
