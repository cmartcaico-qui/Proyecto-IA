import pytest

from fastapi.testclient import TestClient
from servicio.main import app
from casos import CASOS, ejecutar_caso


cliente = TestClient(app)


@pytest.mark.parametrize(
    "caso",
    CASOS,
    ids=[caso["id"] for caso in CASOS]
)
def test_caso(caso):

    ok, estado, cuerpo = ejecutar_caso(
        cliente,
        caso
    )

    assert ok, (
        f"{caso['id']} - {caso['descripcion']}\n"
        f"HTTP esperado: {caso['estado']}\n"
        f"HTTP obtenido: {estado}\n"
        f"Respuesta: {cuerpo}"
    )