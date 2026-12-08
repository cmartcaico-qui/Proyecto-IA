import json
from pathlib import Path

import httpx2
import pytest


URL_BASE = "http://127.0.0.1:8000"
TIMEOUT = 60.0

RUTA_DATOS = (
    Path(__file__).resolve().parent.parent
    / "datos"
    / "compromisos.json"
)


@pytest.fixture(scope="module")
def cliente():

    with httpx2.Client(
        base_url=URL_BASE,
        timeout=TIMEOUT
    ) as cliente:

        try:
            respuesta = cliente.get("/health")
            respuesta.raise_for_status()

        except httpx2.HTTPError:
            pytest.fail(
                "ProjectPulse no está disponible. "
                "Comprueba que Uvicorn esté activo."
            )

        assert respuesta.json() == {"estado": "ok"}

        yield cliente


# CA-01 y CA-02: consulta real con respaldo documental.

def test_consulta_real_con_fuentes(cliente):

    respuesta = cliente.post(
        "/consultas",
        json={
            "pregunta": (
                "¿Cuál es el estado del informe "
                "de avance del programa de prueba?"
            )
        }
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    # CA-01: estructura de la respuesta.
    assert isinstance(datos["respuesta"], str)
    assert isinstance(datos["fuentes"], list)

    # CA-02: fecha de entrega y fuente correcta.
    fechas_validas = (
        "27/11/2026",
        "27-11-2026",
        "27 de noviembre de 2026",
        "2026-11-27"
    )

    assert any(
        fecha in datos["respuesta"].lower()
        for fecha in fechas_validas
    )

    assert "informe_avance_01.txt" in datos["fuentes"]


# CA-03: integridad de los datos de compromisos.

def test_compromisos_reales(cliente):

    respuesta = cliente.get(
        "/compromisos",
        params={"fecha_referencia": "2026-12-01"}
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    with RUTA_DATOS.open(encoding="utf-8") as archivo:
        esperados = json.load(archivo)

    assert len(datos) == 4

    assert {c["id"] for c in datos} == {
        "COMP-001",
        "COMP-002",
        "COMP-003",
        "COMP-004"
    }

    registros = {
        c["id"]: c
        for c in datos
    }

    for esperado in esperados:

        obtenido = registros[esperado["id"]]

        for campo, valor in esperado.items():
            assert obtenido[campo] == valor


# CA-04: abstención ante evidencia insuficiente.

def test_abstencion_real(cliente):

    respuesta = cliente.post(
        "/consultas",
        json={
            "pregunta": (
                "¿Cuál es el presupuesto de infraestructura "
                "del programa de prueba para 2028?"
            )
        }
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["respuesta"] == (
        "No se dispone de información suficiente "
        "en los documentos consultados."
    )

    assert datos["fuentes"] == []


# CA-05: clasificación de vencimientos.

def test_alertas_reales(cliente):

    respuesta = cliente.get(
        "/compromisos",
        params={"fecha_referencia": "2026-12-01"}
    )

    assert respuesta.status_code == 200

    alertas = {
        c["id"]: c["alerta"]
        for c in respuesta.json()
    }

    assert alertas == {
        "COMP-001": "vencido",
        "COMP-002": "por_vencer",
        "COMP-003": "por_vencer",
        "COMP-004": "completado"
    }