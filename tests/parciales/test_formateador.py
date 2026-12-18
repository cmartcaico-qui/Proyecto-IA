from langchain_core.documents import Document

from src.rag_indexer import formatear_contexto


# DATOS CONTROLADOS

def crear_documento(texto, fuente):

    return Document(
        page_content=texto,
        metadata={"fuente": fuente}
    )


# PRUEBA DE CONTRATO

def test_contrato_formateador():

    escenarios = [
        [],
        [
            crear_documento(
                "Informe entregado.",
                "acta_01.txt"
            )
        ],
        [
            crear_documento(
                "Informe entregado.",
                "acta_01.txt"
            ),
            crear_documento(
                "Planificacion aprobada.",
                "acta_02.txt"
            )
        ]
    ]

    for documentos in escenarios:

        resultado = formatear_contexto(documentos)

        assert isinstance(resultado, tuple)
        assert len(resultado) == 2

        contexto, citas = resultado

        assert isinstance(contexto, str)
        assert isinstance(citas, dict)

        assert all(
            isinstance(numero, int)
            for numero in citas
        )

        assert all(
            isinstance(fuente, str)
            for fuente in citas.values()
        )


# PRUEBAS FUNCIONALES

def test_formatear_un_documento():

    documentos = [
        crear_documento(
            "Informe entregado.",
            "acta_01.txt"
        )
    ]

    contexto, citas = formatear_contexto(documentos)

    assert contexto == (
        "[1] Fuente: acta_01.txt\n"
        "Informe entregado."
    )

    assert citas == {
        1: "acta_01.txt"
    }


def test_formatear_varios_documentos():

    documentos = [
        crear_documento(
            "Informe entregado.",
            "acta_01.txt"
        ),
        crear_documento(
            "Planificacion aprobada.",
            "acta_02.txt"
        ),
        crear_documento(
            "Resultados revisados.",
            "informe_01.txt"
        )
    ]

    contexto, citas = formatear_contexto(documentos)

    assert "Informe entregado." in contexto
    assert "Planificacion aprobada." in contexto
    assert "Resultados revisados." in contexto

    assert citas == {
        1: "acta_01.txt",
        2: "acta_02.txt",
        3: "informe_01.txt"
    }


def test_conservar_orden_documentos():

    documentos = [
        crear_documento(
            "Primera evidencia.",
            "documento_b.txt"
        ),
        crear_documento(
            "Segunda evidencia.",
            "documento_a.txt"
        )
    ]

    contexto, citas = formatear_contexto(documentos)

    assert list(citas.keys()) == [1, 2]

    assert list(citas.values()) == [
        "documento_b.txt",
        "documento_a.txt"
    ]

    assert contexto.index(
        "Primera evidencia."
    ) < contexto.index(
        "Segunda evidencia."
    )


def test_documento_sin_fuente():

    documentos = [
        Document(
            page_content="Evidencia sin metadatos.",
            metadata={}
        )
    ]

    contexto, citas = formatear_contexto(documentos)

    assert "[1] Fuente: desconocida" in contexto

    assert citas == {
        1: "desconocida"
    }


def test_fragmentos_misma_fuente():

    documentos = [
        crear_documento(
            "Primer fragmento.",
            "acta_01.txt"
        ),
        crear_documento(
            "Segundo fragmento.",
            "acta_01.txt"
        )
    ]

    contexto, citas = formatear_contexto(documentos)

    assert "[1] Fuente: acta_01.txt" in contexto
    assert "[2] Fuente: acta_01.txt" in contexto

    assert "Primer fragmento." in contexto
    assert "Segundo fragmento." in contexto

    assert citas == {
        1: "acta_01.txt",
        2: "acta_01.txt"
    }


# CASOS LIMITE

def test_lista_vacia():

    resultado = formatear_contexto([])

    assert resultado == ("", {})


def test_conservar_contenido_original():

    texto = (
        "Reunión de planificación.\n"
        "Próxima revisión: 20 de diciembre."
    )

    documentos = [
        crear_documento(
            texto,
            "acta_prueba.txt"
        )
    ]

    contexto, citas = formatear_contexto(documentos)

    assert texto in contexto


def test_no_modificar_documentos():

    documento = crear_documento(
        "Contenido original.",
        "acta_prueba.txt"
    )

    original = documento.model_dump()

    formatear_contexto([documento])

    assert documento.model_dump() == original


def test_separacion_fragmentos():

    documentos = [
        crear_documento(
            "Primer fragmento.",
            "acta_01.txt"
        ),
        crear_documento(
            "Segundo fragmento.",
            "acta_02.txt"
        )
    ]

    contexto, citas = formatear_contexto(documentos)

    assert contexto == (
        "[1] Fuente: acta_01.txt\n"
        "Primer fragmento.\n\n"
        "[2] Fuente: acta_02.txt\n"
        "Segundo fragmento."
    )
