import re
import uuid
from functools import lru_cache

from logs_rag import (
    logger,
    trace_id_var,
    generar_huella,
    HandlerDeTrazabilidad,
    configurar_logger
)
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prevencion_prompt_inyeccion import (
    detectar_inyeccion,
    filtrar_documentos_sospechosos
)
from rag_indexer import (
    cargar_vectorstore,
    formatear_contexto
)
from registro_prompts import RegistroDePrompts

from time import perf_counter

from metricas_consulta import (
    crear_metricas,
    metricas_var,
    medir_etapa
)

# Configuración

BASE_DIR = Path(__file__).resolve().parent

CARPETA_DB = BASE_DIR / "vectorstore_projectpulse"


@lru_cache(maxsize=1)
def obtener_componentes_rag():

    # Cargar configuración y habilitar trazabilidad
    load_dotenv()
    configurar_logger()

    # Cargar el indice persistido
    vs = cargar_vectorstore(str(CARPETA_DB))

    # Recuperación de fragmentos documentales
    # Ajuste experimental: k=6

    retriever = vs.as_retriever(
        search_kwargs={"k": 6}
    )

    """
    retriever = vs.as_retriever(
        search_kwargs={"k": 11}
    )
    """

    # Configurar el modelo

    modelo = ChatGoogleGenerativeAI(
        model="gemini-3.1-flash-lite",
        temperature=0
    )

    # Recuperar la última versión aprobada

    registro = RegistroDePrompts()

    version_activa = registro.ultima_aprobada(
        "prompt_rag_projectpulse"
    )

    # Impedir la ejecución sin un prompt autorizado

    if version_activa is None:

        raise RuntimeError(
            "No existe un prompt aprobado para ProjectPulse"
        )

    PROMPT_SISTEMA = version_activa["texto"]

    print("Versión del prompt:", version_activa["nota"])
    print("Huella del prompt:", version_activa["huella"])
    print("Estado del prompt:", version_activa["estado"])
    print("Aprobado por:", version_activa["aprobado_por"])

    # Plantilla del prompt
    # Separación de roles y delimitación explícita del contexto.

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            PROMPT_SISTEMA
        ),
        (
            "human",
            """
            <contexto>
            {contexto}
            </contexto>

            <pregunta>
            {pregunta}
            </pregunta>
            """
        )
    ])

    # Construir la cadena

    cadena = prompt | modelo | StrOutputParser()

    return retriever, cadena, version_activa

def validar_citas(respuesta, citas):

    referencias = re.findall(r"\[(\d+)\]", respuesta)

    numeros = list(dict.fromkeys(
        int(numero) for numero in referencias
    ))

    fuentes_validas = {
        numero: citas[numero]
        for numero in numeros
        if numero in citas
    }

    referencias_invalidas = [
        numero for numero in numeros
        if numero not in citas
    ]

    return fuentes_validas, referencias_invalidas

def procesar_consulta(pregunta, retriever, cadena):
    # Seguridad de la pregunta del usuario

    with medir_etapa("seguridad_entrada"):
        patrones = detectar_inyeccion(pregunta)

    if patrones:

        metricas = metricas_var.get()

        if metricas is not None:
            metricas["bloqueada_por_inyeccion"] = True

        logger.warning(
            "consulta_bloqueada_por_inyeccion",
            extra={
                "extra_data": {
                    "query_hash": generar_huella(pregunta),
                    "query_len": len(pregunta),
                    "n_patrones": len(patrones)
                }
            }
        )

        return {
            "respuesta": (
                "Consulta bloqueada por detectar "
                "instrucciones potencialmente maliciosas."
            ),
            "fuentes": {}
        }

    # Recuperación de documentos
    with medir_etapa("recuperacion"):

        documentos = retriever.invoke(
            pregunta,
            config={
                "callbacks": [HandlerDeTrazabilidad()],
                "metadata": {
                    "trace_id": trace_id_var.get()
                }
            }
        )

    # Filtrar documentos sospechosos
    with medir_etapa("seguridad_documental"):

        documentos_limpios, documentos_descartados = (
            filtrar_documentos_sospechosos(documentos)
        )

        # Registrar el resultado del filtro de seguridad
    logger.info(
        "seguridad_fin",
        extra={
            "extra_data": {
                "documentos_recuperados": len(documentos),
                "documentos_limpios": len(documentos_limpios),
                "documentos_descartados": len(documentos_descartados)
            }
        }
    )

    # Registrar los fragmentos sospechosos sin exponer su contenido
    for documento, patrones in documentos_descartados:

        logger.warning(
            "documento_descartado_por_inyeccion",
            extra={
                "extra_data": {
                    "documento_hash": generar_huella(
                        documento.page_content
                    ),
                    "n_patrones": len(patrones)
                }
            }
        )
    print("Fragmentos recuperados:", len(documentos))
    print("Fragmentos seguros:", len(documentos_limpios))
    print("Fragmentos descartados:", len(documentos_descartados))

    # Detener la consulta si no existe contexto seguro
    if not documentos_limpios:
        return {
            "respuesta": (
                "No se dispone de información segura "
                "para responder la consulta."
            ),
            "fuentes": {}
        }

    # Construir contexto únicamente con documentos limpios
    with medir_etapa("armado_contexto"):

        contexto, citas = formatear_contexto(documentos_limpios)

    with medir_etapa("cadena_total"):

        respuesta = cadena.invoke(
            {
                "contexto": contexto,
                "pregunta": pregunta
            },
            config={
                "callbacks": [HandlerDeTrazabilidad()],
                "metadata": {
                    "trace_id": trace_id_var.get()
                }
            }
        )

    mensaje_sin_informacion = (
        "No se dispone de información suficiente "
        "en los documentos consultados."
    )

    if respuesta.strip() == mensaje_sin_informacion:
        logger.info(
            "abstencion",
            extra={
                "extra_data": {
                    "motivo": "evidencia_insuficiente"
                }
            }
        )

        return {
            "respuesta": mensaje_sin_informacion,
            "fuentes": {}
        }

    fuentes_validas, referencias_invalidas = validar_citas(
        respuesta,
        citas
    )

    logger.info(
        "validacion_citas",
        extra={
            "extra_data": {
                "referencias_disponibles": len(citas),
                "referencias_validas": len(fuentes_validas),
                "referencias_invalidas": len(referencias_invalidas),
                "validacion_exitosa": bool(fuentes_validas)
                and not referencias_invalidas
            }
        }
    )

    if referencias_invalidas or not fuentes_validas:

        return {
            "respuesta": (
                "No se pudo validar el respaldo documental "
                "de la respuesta. Requiere verificación."
            ),
            "fuentes": {}
        }

    return {
        "respuesta": respuesta,
        "fuentes": fuentes_validas
    }

def responder_consulta(pregunta):

    trace_id = f"trace-{uuid.uuid4().hex}"
    token = trace_id_var.set(trace_id)

    # Crear métricas independientes para cada consulta.
    metricas = crear_metricas()
    token_metricas = metricas_var.set(metricas)

    inicio = perf_counter()

    estado = "error"
    cantidad_fuentes = None
    prompt_huella = None
    tipo_error = None

    try:

        configurar_logger()

        retriever, cadena, version_activa = (
            obtener_componentes_rag()
        )

        prompt_huella = version_activa["huella"]

        logger.info(
            "consulta_inicio",
            extra={
                "extra_data": {
                    "query_len": len(pregunta),
                    "prompt_huella": prompt_huella
                }
            }
        )

        resultado = procesar_consulta(
            pregunta,
            retriever,
            cadena
        )

        cantidad_fuentes = len(resultado["fuentes"])

        if metricas["bloqueada_por_inyeccion"]:
            estado = "bloqueada"

        elif cantidad_fuentes > 0:
            estado = "respondida"

        else:
            estado = "sin_fuentes"

        latencia_ms = round(
            (perf_counter() - inicio) * 1000,
            2
        )

        logger.info(
            "consulta_fin",
            extra={
                "extra_data": {
                    "cantidad_fuentes": cantidad_fuentes,
                    "latencia_ms": latencia_ms
                }
            }
        )

        return resultado

    except Exception as error:

        estado = "error"
        tipo_error = type(error).__name__

        latencia_ms = round(
            (perf_counter() - inicio) * 1000,
            2
        )

        logger.error(
            "consulta_error",
            extra={
                "extra_data": {
                    "tipo_error": tipo_error,
                    "latencia_ms": latencia_ms
                }
            }
        )

        raise

    finally:

        try:

            logger.info(
                "resumen_consulta",
                extra={
                    "extra_data": {
                        "query_hash": generar_huella(pregunta),
                        "query_len": len(pregunta),
                        "prompt_huella": prompt_huella,
                        "estado": estado,
                        "cantidad_fuentes": cantidad_fuentes,
                        "tipo_error": tipo_error,
                        "latencia_total_ms": round(
                            (perf_counter() - inicio) * 1000,
                            2
                        ),
                        **metricas
                    }
                }
            )

        finally:

            metricas_var.reset(token_metricas)
            trace_id_var.reset(token)

if __name__ == "__main__":

    pregunta = (
        "¿Todos los compromisos del programa "
        "se encuentran completados?"
    )

    print("Pregunta:", pregunta)

    resultado = responder_consulta(pregunta)

    print("\n--- RESPUESTA DE PROJECTPULSE ---")
    print(resultado["respuesta"])

    print("\n--- FUENTES CITADAS ---")

    for referencia, fuente in resultado["fuentes"].items():
        print(f"[{referencia}] {fuente}")
