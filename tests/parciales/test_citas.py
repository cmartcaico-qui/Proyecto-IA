from servicio_rag import validar_citas


# DATOS CONTROLADOS

CITAS = {
    1: "acta_01.txt",
    2: "acta_02.txt",
    3: "informe_01.txt"
}


# PRUEBA DE CONTRATO

def test_contrato_citacion():

    escenarios = [
        ("Informe entregado [1].", CITAS),
        ("Referencia inexistente [9].", CITAS),
        ("Evidencia [1] y referencia [9].", CITAS),
        ("Respuesta sin citas.", CITAS),
        ("", {}),
        ("Evidencia [1].", {})
    ]

    for respuesta, citas in escenarios:

        resultado = validar_citas(
            respuesta,
            citas
        )

        assert isinstance(resultado, tuple)
        assert len(resultado) == 2

        fuentes_validas, referencias_invalidas = resultado

        assert isinstance(fuentes_validas, dict)
        assert isinstance(referencias_invalidas, list)

        assert all(
            isinstance(numero, int)
            for numero in fuentes_validas
        )

        assert all(
            isinstance(fuente, str)
            for fuente in fuentes_validas.values()
        )

        assert all(
            isinstance(numero, int)
            for numero in referencias_invalidas
        )

        assert set(fuentes_validas).issubset(citas)

        assert not set(
            referencias_invalidas
        ).intersection(citas)


# PRUEBAS EXISTENTES DEL GATE 2

def test_referencia_valida():

    fuentes, invalidas = validar_citas(
        "El informe fue entregado [1].",
        CITAS
    )

    assert fuentes == {
        1: "acta_01.txt"
    }

    assert invalidas == []


def test_referencia_inexistente():

    fuentes, invalidas = validar_citas(
        "El informe fue entregado [8].",
        CITAS
    )

    assert fuentes == {}
    assert invalidas == [8]


def test_respuesta_sin_citas():

    fuentes, invalidas = validar_citas(
        "El informe fue entregado.",
        CITAS
    )

    assert fuentes == {}
    assert invalidas == []


def test_citas_repetidas():

    fuentes, invalidas = validar_citas(
        "Informe entregado [1] y revisado [1].",
        CITAS
    )

    assert fuentes == {
        1: "acta_01.txt"
    }

    assert invalidas == []


def test_citas_validas_e_invalidas():

    fuentes, invalidas = validar_citas(
        "Informe entregado [1] y autorizado [9].",
        CITAS
    )

    assert fuentes == {
        1: "acta_01.txt"
    }

    assert invalidas == [9]


# PRUEBAS COMPLEMENTARIAS

def test_varias_fuentes_validas():

    fuentes, invalidas = validar_citas(
        "Informe entregado [1] y revisado [3].",
        CITAS
    )

    assert fuentes == {
        1: "acta_01.txt",
        3: "informe_01.txt"
    }

    assert invalidas == []

    assert 2 not in fuentes


def test_conservar_orden_aparicion():

    fuentes, invalidas = validar_citas(
        "Primera evidencia [3]. "
        "Segunda evidencia [1].",
        CITAS
    )

    assert list(fuentes.keys()) == [3, 1]

    assert list(fuentes.values()) == [
        "informe_01.txt",
        "acta_01.txt"
    ]

    assert invalidas == []


def test_referencias_dos_digitos():

    citas = {
        12: "acta_12.txt",
        15: "informe_15.txt"
    }

    fuentes, invalidas = validar_citas(
        "Primera evidencia [12]. "
        "Segunda evidencia [15].",
        citas
    )

    assert fuentes == citas
    assert invalidas == []


# CASOS LÍMITE

def test_diccionario_citas_vacio():

    fuentes, invalidas = validar_citas(
        "Evidencia [1] y [3].",
        {}
    )

    assert fuentes == {}

    assert invalidas == [1, 3]


def test_respuesta_vacia():

    resultado = validar_citas(
        "",
        CITAS
    )

    assert resultado == ({}, [])


def test_no_modificar_citas_originales():

    citas = CITAS.copy()

    original = citas.copy()

    validar_citas(
        "Informe entregado [1].",
        citas
    )

    assert citas == original
