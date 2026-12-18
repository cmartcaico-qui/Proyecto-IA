import sys
from types import ModuleType
from unittest.mock import MagicMock

import pytest

from servicio.logica import responder


# SIMULACIÓN DEL SERVICIO RAG

@pytest.fixture
def rag_simulado(monkeypatch):

    modulo_falso = ModuleType("servicio_rag")

    modulo_falso.responder_consulta = MagicMock()

    # Proteger tambien la ruta de importacion.
    monkeypatch.setattr(
        sys,
        "path",
        list(sys.path)
    )

    monkeypatch.setitem(
        sys.modules,
        "servicio_rag",
        modulo_falso
    )

    return modulo_falso.responder_consulta


# PRUEBAS DE CONTRATO

def test_contrato_adaptador(rag_simulado):

    escenarios = [
        {
            "respuesta": "Informe entregado [3].",
            "fuentes": {
                3: "informe_prueba.txt"
            }
        },
        {
            "respuesta": "Informacion insuficiente.",
            "fuentes": {}
        }
    ]

    for escenario in escenarios:

        rag_simulado.return_value = escenario

        resultado = responder(
            "Consulta de prueba"
        )

        assert isinstance(resultado, tuple)
        assert len(resultado) == 2

        respuesta, fuentes = resultado

        assert isinstance(respuesta, str)
        assert isinstance(fuentes, list)

        assert all(
            isinstance(fuente, str)
            for fuente in fuentes
        )


# RENUMERACIÓN DE CITAS

def test_renumerar_citas(rag_simulado):

    rag_simulado.return_value = {
        "respuesta": (
            "Informe entregado [3]. "
            "Planificacion aprobada [5]."
        ),
        "fuentes": {
            3: "informe_prueba.txt",
            5: "acta_prueba.txt"
        }
    }

    respuesta, fuentes = responder(
        "Consulta de prueba"
    )

    assert respuesta == (
        "Informe entregado [1]. "
        "Planificacion aprobada [2]."
    )

    assert fuentes == [
        "informe_prueba.txt",
        "acta_prueba.txt"
    ]


def test_citas_repetidas(rag_simulado):

    rag_simulado.return_value = {
        "respuesta": (
            "Informe entregado [4]. "
            "Informe revisado [4]."
        ),
        "fuentes": {
            4: "informe_prueba.txt"
        }
    }

    respuesta, fuentes = responder(
        "Consulta de prueba"
    )

    assert respuesta == (
        "Informe entregado [1]. "
        "Informe revisado [1]."
    )

    assert fuentes == [
        "informe_prueba.txt"
    ]


def test_conservar_orden_fuentes(rag_simulado):

    rag_simulado.return_value = {
        "respuesta": (
            "Primera evidencia [8]. "
            "Segunda evidencia [2]."
        ),
        "fuentes": {
            8: "acta_prueba.txt",
            2: "informe_prueba.txt"
        }
    }

    respuesta, fuentes = responder(
        "Consulta de prueba"
    )

    assert respuesta == (
        "Primera evidencia [1]. "
        "Segunda evidencia [2]."
    )

    assert fuentes == [
        "acta_prueba.txt",
        "informe_prueba.txt"
    ]


def test_citas_dos_digitos(rag_simulado):

    rag_simulado.return_value = {
        "respuesta": (
            "Primera evidencia [12]. "
            "Segunda evidencia [15]."
        ),
        "fuentes": {
            12: "acta_prueba.txt",
            15: "informe_prueba.txt"
        }
    }

    respuesta, fuentes = responder(
        "Consulta de prueba"
    )

    assert respuesta == (
        "Primera evidencia [1]. "
        "Segunda evidencia [2]."
    )

    assert len(fuentes) == 2


# CASOS LIMITE

def test_respuesta_sin_evidencia(rag_simulado):

    mensaje = (
        "No se dispone de informacion suficiente "
        "en los documentos consultados."
    )

    rag_simulado.return_value = {
        "respuesta": mensaje,
        "fuentes": {}
    }

    resultado = responder(
        "Consulta sin respaldo"
    )

    assert resultado == (mensaje, [])


def test_referencia_desconocida(rag_simulado):

    rag_simulado.return_value = {
        "respuesta": "Evidencia [3]. Referencia [9].",
        "fuentes": {
            3: "acta_prueba.txt"
        }
    }

    respuesta, fuentes = responder(
        "Consulta de prueba"
    )

    assert respuesta == (
        "Evidencia [1]. Referencia [9]."
    )

    assert fuentes == [
        "acta_prueba.txt"
    ]


# COMUNICACION CON EL SERVICIO RAG

def test_conservar_pregunta_original(rag_simulado):

    rag_simulado.return_value = {
        "respuesta": "Respuesta simulada.",
        "fuentes": {}
    }

    pregunta = (
        "¿Cuales son los compromisos pendientes?"
    )

    responder(pregunta)

    rag_simulado.assert_called_once_with(
        pregunta
    )


def test_propagar_error_rag(rag_simulado):

    rag_simulado.side_effect = RuntimeError(
        "Error simulado del servicio RAG"
    )

    with pytest.raises(
        RuntimeError,
        match="Error simulado del servicio RAG"
    ):

        responder("Consulta de prueba")


def test_citas_ya_consecutivas(rag_simulado):

    rag_simulado.return_value = {
        "respuesta": (
            "Informe entregado [1]. "
            "Planificacion aprobada [2]."
        ),
        "fuentes": {
            1: "informe_prueba.txt",
            2: "acta_prueba.txt"
        }
    }

    respuesta, fuentes = responder(
        "Consulta de prueba"
    )

    assert respuesta == (
        "Informe entregado [1]. "
        "Planificacion aprobada [2]."
    )

    assert fuentes == [
        "informe_prueba.txt",
        "acta_prueba.txt"
    ]
