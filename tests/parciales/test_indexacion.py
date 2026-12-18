import pytest

from langchain_core.documents import Document

from src.rag_indexer import (
    verificar_integridad,
    generar_ids_chunks
)


# DATOS CONTROLADOS

def crear_documento(texto, fuente):

    return Document(
        page_content=texto,
        metadata={"fuente": fuente}
    )


# PRUEBAS DE CONTRATO

def test_contrato_identificadores():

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

        resultado = generar_ids_chunks(
            documentos
        )

        assert isinstance(resultado, list)

        assert len(resultado) == len(documentos)

        for identificador in resultado:

            assert isinstance(
                identificador, str
            )

            assert len(identificador) == 64

            assert all(
                caracter in "0123456789abcdef"
                for caracter in identificador
            )


def test_contrato_integridad():

    documentos = [
        crear_documento(
            "Informe entregado.",
            "acta_01.txt"
        )
    ]

    corpus = ["Informe entregado."]

    resultado = verificar_integridad(
        documentos,
        corpus
    )

    assert resultado is None


# IDENTIFICADORES DETERMINISTAS

def test_reproducibilidad_identificadores():

    documentos = [
        crear_documento(
            "Informe entregado.",
            "acta_01.txt"
        ),
        crear_documento(
            "Planificacion aprobada.",
            "acta_01.txt"
        )
    ]

    primera_ejecucion = generar_ids_chunks(
        documentos
    )

    segunda_ejecucion = generar_ids_chunks(
        documentos
    )

    assert primera_ejecucion == segunda_ejecucion


def test_cambio_contenido():

    original = crear_documento(
        "Informe pendiente.",
        "acta_01.txt"
    )

    modificado = crear_documento(
        "Informe entregado.",
        "acta_01.txt"
    )

    ids_originales = generar_ids_chunks(
        [original]
    )

    ids_modificados = generar_ids_chunks(
        [modificado]
    )

    assert ids_originales != ids_modificados


def test_cambio_fuente():

    documento_a = crear_documento(
        "Mismo contenido.",
        "acta_01.txt"
    )

    documento_b = crear_documento(
        "Mismo contenido.",
        "acta_02.txt"
    )

    ids_a = generar_ids_chunks(
        [documento_a]
    )

    ids_b = generar_ids_chunks(
        [documento_b]
    )

    assert ids_a != ids_b


def test_fragmentos_iguales_distinta_posicion():

    documentos = [
        crear_documento(
            "Contenido repetido.",
            "acta_01.txt"
        ),
        crear_documento(
            "Contenido repetido.",
            "acta_01.txt"
        )
    ]

    resultado = generar_ids_chunks(
        documentos
    )

    assert len(resultado) == 2

    assert resultado[0] != resultado[1]


def test_posiciones_independientes_por_fuente():

    documento_a = crear_documento(
        "Contenido A.",
        "acta_01.txt"
    )

    documento_b = crear_documento(
        "Contenido B.",
        "acta_02.txt"
    )

    ids_individuales = generar_ids_chunks(
        [documento_b]
    )

    ids_conjuntos = generar_ids_chunks(
        [documento_a, documento_b]
    )

    assert ids_individuales[0] == ids_conjuntos[1]


def test_documento_sin_fuente():

    documento = Document(
        page_content="Contenido sin fuente.",
        metadata={}
    )

    primera_ejecucion = generar_ids_chunks(
        [documento]
    )

    segunda_ejecucion = generar_ids_chunks(
        [documento]
    )

    assert len(primera_ejecucion) == 1

    assert primera_ejecucion == segunda_ejecucion


def test_identificadores_lista_vacia():

    assert generar_ids_chunks([]) == []


# INTEGRIDAD DOCUMENTAL

def test_fragmentos_validos():

    corpus = [
        "Informe entregado.",
        "Planificacion aprobada."
    ]

    documentos = [
        crear_documento(
            corpus[0],
            "acta_01.txt"
        ),
        crear_documento(
            corpus[1],
            "acta_02.txt"
        )
    ]

    resultado = verificar_integridad(
        documentos,
        corpus
    )

    assert resultado is None


@pytest.mark.parametrize(
    "contenido",
    ["", "   \n\t"]
)
def test_rechazar_fragmentos_vacios(contenido):

    documentos = [
        crear_documento(
            "Fragmento valido.",
            "acta_01.txt"
        ),
        crear_documento(
            contenido,
            "acta_02.txt"
        )
    ]

    corpus = ["Fragmento valido."]

    with pytest.raises(ValueError):

        verificar_integridad(
            documentos,
            corpus
        )


def test_fragmentos_duplicados(capsys):

    documentos = [
        crear_documento(
            "Contenido repetido.",
            "acta_01.txt"
        ),
        crear_documento(
            "Contenido repetido.",
            "acta_01.txt"
        )
    ]

    corpus = ["Contenido repetido."]

    resultado = verificar_integridad(
        documentos,
        corpus
    )

    salida = capsys.readouterr().out

    assert resultado is None

    assert "duplicad" in salida.lower()


def test_no_modificar_documentos():

    documento = crear_documento(
        "Contenido original.",
        "acta_01.txt"
    )

    original = documento.model_dump()

    generar_ids_chunks([documento])

    verificar_integridad(
        [documento],
        ["Contenido original."]
    )

    assert documento.model_dump() == original
