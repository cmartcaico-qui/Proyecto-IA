from datetime import date

import pytest
from fastapi.testclient import TestClient

from servicio.main import app
from servicio.compromisos import (
    clasificar_vencimiento,
    listar_compromisos
)

cliente = TestClient(app)

FECHA_REFERENCIA = date(2026, 12, 1)

@pytest.mark.parametrize(
    "estado, fecha_limite, alerta_esperada",
    [
        # Compromisos vencidos
        ("pendiente", "2026-11-25", "vencido"),
        ("pendiente", "2026-11-30", "vencido"),

        # Vencimiento en la fecha de referencia
        ("pendiente", "2026-12-01", "vence_hoy"),

        # Próximos a vencer: entre 1 y 7 días
        ("pendiente", "2026-12-02", "por_vencer"),
        ("pendiente", "2026-12-04", "por_vencer"),
        ("pendiente", "2026-12-05", "por_vencer"),
        ("pendiente", "2026-12-08", "por_vencer"),

        # En plazo: más de 7 días
        ("pendiente", "2026-12-09", "en_plazo"),
        ("pendiente", "2026-12-15", "en_plazo"),

        # Compromisos sin fecha
        ("pendiente", None, "sin_plazo"),

        # El estado completado tiene prioridad
        ("completado", "2026-11-30", "completado"),
        ("completado", "2026-12-01", "completado"),
        ("completado", "2026-12-08", "completado"),
        ("completado", "2026-12-15", "completado"),
        ("completado", None, "completado"),
    ]
)


def test_clasificar_vencimiento(
    estado,
    fecha_limite,
    alerta_esperada
):
    compromiso = {
        "estado": estado,
        "fecha_limite": fecha_limite
    }

    assert clasificar_vencimiento(
        compromiso,
        FECHA_REFERENCIA
    ) == alerta_esperada


def test_listar_compromisos():

    resultado = listar_compromisos(FECHA_REFERENCIA)

    assert len(resultado) == 4

    alertas = {
        c["id"]: c["alerta"]
        for c in resultado
    }

    assert alertas["COMP-001"] == "vencido"
    assert alertas["COMP-002"] == "por_vencer"
    assert alertas["COMP-003"] == "por_vencer"
    assert alertas["COMP-004"] == "completado"


def test_endpoint_compromisos():

    respuesta = cliente.get(
        "/compromisos",
        params={"fecha_referencia": "2026-12-01"}
    )

    assert respuesta.status_code == 200

    datos = {
        c["id"]: c
        for c in respuesta.json()
    }

    assert len(datos) == 4
    assert datos["COMP-001"]["alerta"] == "vencido"
    assert datos["COMP-002"]["alerta"] == "por_vencer"

    assert datos["COMP-002"]["responsable"] == (
        "Equipo de instrucción"
    )

    assert datos["COMP-002"]["fuentes"] == [
        "acta_reunion_02.txt"
    ]


def test_fecha_invalida():

    respuesta = cliente.get(
        "/compromisos",
        params={"fecha_referencia": "fecha-incorrecta"}
    )

    assert respuesta.status_code == 422
    assert respuesta.json()["codigo"] == "entrada_invalida"