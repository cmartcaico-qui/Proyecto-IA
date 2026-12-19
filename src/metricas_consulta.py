from contextlib import contextmanager
from contextvars import ContextVar
from time import perf_counter


# Métricas aisladas por consulta.
metricas_var = ContextVar(
    "metricas_consulta",
    default=None
)


def crear_metricas():

    return {
        "latencias_ms": {},
        "tokens_entrada": None,
        "tokens_salida": None,
        "tokens_totales": None,
        "tokens_embedding_estimados": None,
        "costo_generacion_estimado_usd": None,
        "costo_embedding_estimado_usd": None,
        "bloqueada_por_inyeccion": False
    }

@contextmanager
def medir_etapa(etapa):

    inicio = perf_counter()

    try:
        yield

    finally:

        metricas = metricas_var.get()

        if metricas is not None:

            duracion = round(
                (perf_counter() - inicio) * 1000,
                2
            )

            metricas["latencias_ms"][etapa] = duracion