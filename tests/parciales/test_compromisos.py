import json
from datetime import date

import pytest

from servicio import compromisos as modulo
from servicio.esquemas import Compromiso


# DATOS CONTROLADOS

FECHA_REFERENCIA = date(2026, 12, 1)


@pytest.fixture
def datos_compromisos():

    return [
        {
            "id": "COMP-001",
            "proyecto": "Proyecto de prueba",
            "compromiso": "Entregar informe",
            "responsable": "Equipo de prueba",
            "fecha_limite": "2026-11-30",
            "estado": "pendiente",
            "fuentes": ["acta_prueba.txt"]
        },
        {
            "id": "COMP-002",
            "proyecto": "Proyecto de prueba",
            "compromiso": "Revisar planificación",
            "responsable": "Equipo de prueba",
            "fecha_limite": "2026-12-08",
            "estado": "pendiente",
            "fuentes": ["informe_prueba.txt"]
        },
        {
            "id": "COMP-003",
            "proyecto": "Proyecto de prueba",
            "compromiso": "Validar resultados",
            "responsable": None,
            "fecha_limite": None,
            "estado": "completado",
            "fuentes": []
        }
    ]


# PRUEBAS DE CONTRATO

def test_contrato_clasificacion():

    alertas_permitidas = {
        "vencido",
        "vence_hoy",
        "por_vencer",
        "en_plazo",
        "sin_plazo",
        "completado"
    }

    casos = [
        ("pendiente", "2026-11-30"),
        ("pendiente", "2026-12-01"),
        ("pendiente", "2026-12-08"),
        ("pendiente", "2026-12-09"),
        ("pendiente", None),
        ("completado", None)
    ]

    for estado, fecha_limite in casos:

        resultado = modulo.clasificar_vencimiento(
            {
                "estado": estado,
                "fecha_limite": fecha_limite
            },
            FECHA_REFERENCIA
        )

        assert isinstance(resultado, str)
        assert resultado in alertas_permitidas


def test_contrato_listado(
    monkeypatch,
    datos_compromisos
):

    for datos in [datos_compromisos, []]:

        monkeypatch.setattr(
            modulo,
            "cargar_compromisos",
            lambda: datos
        )

        resultado = modulo.listar_compromisos(
            FECHA_REFERENCIA
        )

        assert isinstance(resultado, list)

        for registro in resultado:

            assert isinstance(registro, dict)

            validado = Compromiso.model_validate(
                registro
            )

            assert isinstance(validado, Compromiso)


def test_contrato_obtener(
    monkeypatch,
    datos_compromisos
):

    monkeypatch.setattr(
        modulo,
        "cargar_compromisos",
        lambda: datos_compromisos
    )

    encontrado = modulo.obtener_compromiso(
        "COMP-001",
        FECHA_REFERENCIA
    )

    inexistente = modulo.obtener_compromiso(
        "COMP-999",
        FECHA_REFERENCIA
    )

    assert isinstance(encontrado, dict)

    assert isinstance(
        Compromiso.model_validate(encontrado),
        Compromiso
    )

    assert inexistente is None


# CLASIFICACION DE VENCIMIENTOS

@pytest.mark.parametrize(
    "estado, fecha_limite, alerta_esperada",
    [
        ("pendiente", "2026-11-25", "vencido"),
        ("pendiente", "2026-11-30", "vencido"),
        ("pendiente", "2026-12-01", "vence_hoy"),
        ("pendiente", "2026-12-02", "por_vencer"),
        ("pendiente", "2026-12-04", "por_vencer"),
        ("pendiente", "2026-12-05", "por_vencer"),
        ("pendiente", "2026-12-08", "por_vencer"),
        ("pendiente", "2026-12-09", "en_plazo"),
        ("pendiente", "2026-12-15", "en_plazo"),
        ("pendiente", None, "sin_plazo"),
        ("completado", "2026-11-30", "completado"),
        ("completado", "2026-12-01", "completado"),
        ("completado", "2026-12-08", "completado"),
        ("completado", "2026-12-15", "completado"),
        ("completado", None, "completado")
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

    resultado = modulo.clasificar_vencimiento(
        compromiso,
        FECHA_REFERENCIA
    )

    assert resultado == alerta_esperada


# CARGA DE DATOS

def test_cargar_compromisos(
    tmp_path,
    monkeypatch,
    datos_compromisos
):

    archivo = tmp_path / "compromisos_prueba.json"

    archivo.write_text(
        json.dumps(
            datos_compromisos,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    monkeypatch.setattr(
        modulo,
        "RUTA_DATOS",
        archivo
    )

    resultado = modulo.cargar_compromisos()

    assert resultado == datos_compromisos


def test_cargar_archivo_inexistente(
    tmp_path,
    monkeypatch
):

    monkeypatch.setattr(
        modulo,
        "RUTA_DATOS",
        tmp_path / "inexistente.json"
    )

    with pytest.raises(FileNotFoundError):

        modulo.cargar_compromisos()


def test_cargar_json_invalido(
    tmp_path,
    monkeypatch
):

    archivo = tmp_path / "invalido.json"

    archivo.write_text(
        "contenido no valido",
        encoding="utf-8"
    )

    monkeypatch.setattr(
        modulo,
        "RUTA_DATOS",
        archivo
    )

    with pytest.raises(json.JSONDecodeError):

        modulo.cargar_compromisos()


# LISTADO DE COMPROMISOS

def test_listar_compromisos(
    monkeypatch,
    datos_compromisos
):

    monkeypatch.setattr(
        modulo,
        "cargar_compromisos",
        lambda: datos_compromisos
    )

    resultado = modulo.listar_compromisos(
        FECHA_REFERENCIA
    )

    assert len(resultado) == 3

    alertas = {
        registro["id"]: registro["alerta"]
        for registro in resultado
    }

    assert alertas == {
        "COMP-001": "vencido",
        "COMP-002": "por_vencer",
        "COMP-003": "completado"
    }


def test_listar_sin_modificar_originales(
    monkeypatch,
    datos_compromisos
):

    monkeypatch.setattr(
        modulo,
        "cargar_compromisos",
        lambda: datos_compromisos
    )

    resultado = modulo.listar_compromisos(
        FECHA_REFERENCIA
    )

    assert all(
        "alerta" in registro
        for registro in resultado
    )

    assert all(
        "alerta" not in registro
        for registro in datos_compromisos
    )


def test_listado_vacio(monkeypatch):

    monkeypatch.setattr(
        modulo,
        "cargar_compromisos",
        lambda: []
    )

    resultado = modulo.listar_compromisos(
        FECHA_REFERENCIA
    )

    assert resultado == []


# BUSQUEDA DE COMPROMISOS

def test_obtener_compromiso_existente(
    monkeypatch,
    datos_compromisos
):

    monkeypatch.setattr(
        modulo,
        "cargar_compromisos",
        lambda: datos_compromisos
    )

    resultado = modulo.obtener_compromiso(
        "COMP-002",
        FECHA_REFERENCIA
    )

    assert resultado["id"] == "COMP-002"
    assert resultado["alerta"] == "por_vencer"

    assert resultado["fuentes"] == [
        "informe_prueba.txt"
    ]


def test_obtener_compromiso_inexistente(
    monkeypatch,
    datos_compromisos
):

    monkeypatch.setattr(
        modulo,
        "cargar_compromisos",
        lambda: datos_compromisos
    )

    resultado = modulo.obtener_compromiso(
        "COMP-999",
        FECHA_REFERENCIA
    )

    assert resultado is None
