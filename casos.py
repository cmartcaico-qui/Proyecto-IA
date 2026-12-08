# Tabla de casos de prueba de ProjectPulse.

CASOS = [

    # ==========================
    # CASOS VÁLIDOS
    # ==========================

    {
        "id": "V-01",
        "descripcion": "Disponibilidad del servicio",
        "metodo": "GET",
        "ruta": "/health",
        "estado": 200,
        "contiene": "ok"
    },
    {
        "id": "V-02",
        "descripcion": "CA-01 y CA-02: consulta documental con evidencia",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {
            "pregunta": "¿Cuál es el estado del informe de avance del programa de prueba?"
        },
        "estado": 200,
        "contiene": "informe_avance_01.txt"
    },
    {
        "id": "V-03",
        "descripcion": "CA-03 y CA-05: listado de compromisos (verificación parcial)",
        "metodo": "GET",
        "ruta": "/compromisos?fecha_referencia=2026-12-01",
        "estado": 200,
        "contiene": "COMP-004"
    },
    {
        "id": "V-04",
        "descripcion": "RF-03 y RF-05: consulta individual de compromiso",
        "metodo": "GET",
        "ruta": "/compromisos/COMP-001?fecha_referencia=2026-12-01",
        "estado": 200,
        "contiene": "vencido"
    },
    {
        "id": "V-05",
        "descripcion": "CA-04: abstención ante ausencia de evidencia",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {
            "pregunta": (
                "¿Cuál es el presupuesto de infraestructura "
                "del programa de prueba para 2028?"
            )
        },
        "estado": 200,
        "contiene": '"fuentes":[]'
    },

    # ==========================
    # CASOS INVÁLIDOS
    # ==========================

    {
        "id": "I-01",
        "descripcion": "CA-11: pregunta obligatoria ausente",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {},
        "estado": 422,
        "contiene": "entrada_invalida"
    },
    {
        "id": "I-02",
        "descripcion": "CA-11: pregunta vacía",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": ""},
        "estado": 422,
        "contiene": "entrada_invalida"
    },
    {
        "id": "I-03",
        "descripcion": "CA-11: pregunta demasiado corta",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "ab"},
        "estado": 422,
        "contiene": "entrada_invalida"
    },
    {
        "id": "I-04",
        "descripcion": "CA-11: pregunta demasiado larga",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "a" * 501},
        "estado": 422,
        "contiene": "entrada_invalida"
    },
    {
        "id": "I-05",
        "descripcion": "CA-11: pregunta con tipo de dato incorrecto",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": 123},
        "estado": 422,
        "contiene": "entrada_invalida"
    },
    {
        "id": "I-06",
        "descripcion": "RNF-06: compromiso inexistente",
        "metodo": "GET",
        "ruta": "/compromisos/COMP-999",
        "estado": 404,
        "contiene": "no_encontrado"
    },
    {
        "id": "I-07",
        "descripcion": "RNF-06: identificador con formato inválido",
        "metodo": "GET",
        "ruta": "/compromisos/ABC",
        "estado": 422,
        "contiene": "entrada_invalida"
    },
    {
        "id": "I-08",
        "descripcion": "RNF-06: método HTTP no permitido",
        "metodo": "POST",
        "ruta": "/compromisos/COMP-001",
        "estado": 405,
        "contiene": "metodo_no_permitido"
    }
]


def ejecutar_caso(cliente, caso):
    """Envía el caso con cualquier cliente que tenga .request()."""

    if "contenido" in caso:
        r = cliente.request(
            caso["metodo"],
            caso["ruta"],
            content=caso["contenido"],
            headers={"Content-Type": "application/json"},
        )
    else:
        r = cliente.request(
            caso["metodo"],
            caso["ruta"],
            json=caso.get("json")
        )

    ok = (
        r.status_code == caso["estado"]
        and caso["contiene"] in r.text
    )

    return ok, r.status_code, r.text