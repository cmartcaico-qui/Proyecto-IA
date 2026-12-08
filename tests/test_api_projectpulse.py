from fastapi.testclient import TestClient

from servicio.main import app
import servicio.main as api

cliente = TestClient(app)

def test_health():
    respuesta = cliente.get("/health")

    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "ok"}

def test_consulta_valida(monkeypatch):
    def respuesta_simulada(pregunta):
        return (
            "El informe fue entregado el 27/11/2026 [1].",
            ["informe_avance_01.txt"]
        )

    monkeypatch.setattr(api, "responder", respuesta_simulada)

    respuesta = cliente.post(
        "/consultas",
        json={
            "pregunta": "¿Cuál es el estado del informe de avance?"
        }
    )

    assert respuesta.status_code == 200
    assert "27/11/2026" in respuesta.json()["respuesta"]
    assert "informe_avance_01.txt" in respuesta.json()["fuentes"]

def test_consulta_sin_evidencia(monkeypatch):
    def respuesta_simulada(pregunta):
        return (
            "No se dispone de información suficiente.",
            []
        )

    monkeypatch.setattr(api, "responder", respuesta_simulada)

    respuesta = cliente.post(
        "/consultas",
        json={
            "pregunta": "¿Cuál es el presupuesto aprobado para 2028?"
        }
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["fuentes"] == []

def test_consulta_sin_pregunta():
    respuesta = cliente.post("/consultas", json={})

    assert respuesta.status_code == 422

def test_pregunta_vacia():
    respuesta = cliente.post(
        "/consultas",
        json={"pregunta": ""}
    )

    assert respuesta.status_code == 422

def test_pregunta_solo_espacios():
    respuesta = cliente.post(
        "/consultas",
        json={"pregunta": "     "}
    )

    assert respuesta.status_code == 422

def test_pregunta_corta():
    respuesta = cliente.post(
        "/consultas",
        json={"pregunta": "a"}
    )

    assert respuesta.status_code == 422

def test_pregunta_larga():
    respuesta = cliente.post(
        "/consultas",
        json={"pregunta": "a" * 501}
    )

    assert respuesta.status_code == 422

def test_pregunta_tipo_incorrecto():
    respuesta = cliente.post(
        "/consultas",
        json={"pregunta": 123}
    )

    assert respuesta.status_code == 422

def test_error_404():
    respuesta = cliente.get("/ruta_inexistente")

    assert respuesta.status_code == 404
    assert respuesta.json()["codigo"] == "no_encontrado"

def test_error_405():
    respuesta = cliente.get("/consultas")

    assert respuesta.status_code == 405
    assert respuesta.json()["codigo"] == "metodo_no_permitido"

def test_error_422_personalizado():
    respuesta = cliente.post("/consultas", json={})

    assert respuesta.status_code == 422

    datos = respuesta.json()

    assert datos["codigo"] == "entrada_invalida"
    assert datos["campos"][0]["campo"] == "pregunta"
    assert "input" not in datos["campos"][0]

def test_error_500(monkeypatch):

    def fallo_simulado(pregunta):
        raise RuntimeError("Error interno simulado")

    monkeypatch.setattr(api, "responder", fallo_simulado)

    cliente_error = TestClient(
        app,
        raise_server_exceptions=False
    )

    respuesta = cliente_error.post(
        "/consultas",
        json={"pregunta": "¿Cuáles son los compromisos pendientes?"}
    )

    assert respuesta.status_code == 500
    assert respuesta.json()["codigo"] == "error_interno"
    assert "Error interno simulado" not in respuesta.text