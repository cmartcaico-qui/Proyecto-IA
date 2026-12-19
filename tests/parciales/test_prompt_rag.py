from unittest.mock import MagicMock

from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

import servicio_rag as modulo


def test_separacion_roles_y_delimitacion_contexto(monkeypatch):

    mensajes_recibidos = []

    # Simular el modelo sin realizar llamadas a Gemini.
    def modelo_simulado(entrada):

        mensajes_recibidos.extend(entrada.to_messages())

        return AIMessage(
            content="El informe fue entregado [1]."
        )

    monkeypatch.setattr(
        modulo,
        "ChatGoogleGenerativeAI",
        lambda **kwargs: RunnableLambda(modelo_simulado)
    )

    # Simular el vectorstore.
    monkeypatch.setattr(
        modulo,
        "cargar_vectorstore",
        MagicMock()
    )

    monkeypatch.setattr(
        modulo,
        "configurar_logger",
        MagicMock()
    )

    modulo.obtener_componentes_rag.cache_clear()

    try:

        _, cadena, version = modulo.obtener_componentes_rag()

        resultado = cadena.invoke({
            "contexto": "El informe fue entregado.",
            "pregunta": "¿Cuál es el estado del informe?"
        })

        # Capa 1: separación de roles.
        assert len(mensajes_recibidos) == 2

        assert mensajes_recibidos[0].type == "system"
        assert mensajes_recibidos[1].type == "human"

        assert mensajes_recibidos[0].content == version["texto"]

        # Capa 2: delimitación del contexto y la pregunta.
        contenido = mensajes_recibidos[1].content

        assert "<contexto>" in contenido
        assert "</contexto>" in contenido

        assert "<pregunta>" in contenido
        assert "</pregunta>" in contenido

        contexto = contenido.split(
            "<contexto>"
        )[1].split("</contexto>")[0].strip()

        pregunta = contenido.split(
            "<pregunta>"
        )[1].split("</pregunta>")[0].strip()

        assert contexto == "El informe fue entregado."
        assert pregunta == "¿Cuál es el estado del informe?"

        # Verificar que la cadena devuelve texto.
        assert resultado == "El informe fue entregado [1]."

    finally:

        modulo.obtener_componentes_rag.cache_clear()