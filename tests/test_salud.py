import pytest

from fastapi.testclient import TestClient
from servicio.main import app


@pytest.mark.parametrize(
    "ruta",
    ["/health", "/salud"]
)
def test_disponibilidad_servicio(ruta):

    with TestClient(app) as cliente:

        respuesta = cliente.get(ruta)

    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "ok"}