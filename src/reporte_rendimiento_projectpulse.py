import json

from pathlib import Path
from datetime import date
from statistics import mean, median


BASE_DIR = Path(__file__).resolve().parent

RUTA_LOGS = BASE_DIR / "logs_projectpulse.jsonl"

RUTA_REPORTE = (
    BASE_DIR / "resultados_rendimiento_projectpulse.json"
)


def consolidar_consultas():

    consultas = {}

    with RUTA_LOGS.open(encoding="utf-8") as archivo:

        for linea in archivo:

            if not linea.strip():
                continue

            evento = json.loads(linea)

            trace_id = evento.get("trace_id")

            if not trace_id:
                continue

            consulta = consultas.setdefault(
                trace_id,
                {
                    "trace_id": trace_id,
                    "prompt_huella": None,
                    "input_tokens": None,
                    "output_tokens": None,
                    "total_tokens": None,
                    "tokens_embedding_estimados": None,
                    "costo_generacion_usd": None,
                    "costo_embedding_usd": None,
                    "latencia_ms": None,
                    "estado": "incompleta"
                }
            )

            mensaje = evento.get("msg")

            if mensaje == "consulta_inicio":

                consulta["prompt_huella"] = evento.get(
                    "prompt_huella"
                )

            elif evento.get("evento") == "consumo_llm":

                consulta["input_tokens"] = evento.get(
                    "input_tokens"
                )

                consulta["output_tokens"] = evento.get(
                    "output_tokens"
                )

                consulta["total_tokens"] = evento.get(
                    "total_tokens"
                )

                consulta["costo_generacion_usd"] = evento.get(
                    "costo_generacion_estimado_usd"
                )

            elif mensaje == "consumo_embedding_estimado":

                consulta["tokens_embedding_estimados"] = (
                    evento.get("tokens_estimados")
                )

                consulta["costo_embedding_usd"] = evento.get(
                    "costo_embedding_estimado_usd"
                )

            elif mensaje == "consulta_fin":

                consulta["latencia_ms"] = evento.get(
                    "latencia_ms"
                )

                consulta["estado"] = "finalizada"

            elif mensaje == "consulta_error":

                consulta["estado"] = "error"

    return list(consultas.values())


def generar_reporte():

    consultas = consolidar_consultas()

    # Seleccionar consultas con todas las metricas disponibles

    campos_requeridos = [
        "latencia_ms",
        "input_tokens",
        "output_tokens",
        "total_tokens",
        "tokens_embedding_estimados",
        "costo_generacion_usd",
        "costo_embedding_usd"
    ]

    completas = [
        c for c in consultas
        if c["estado"] == "finalizada"
        and all(
            c[campo] is not None
            for campo in campos_requeridos
        )
    ]

    if not completas:

        print("No existen consultas con metricas completas.")
        return

    for consulta in completas:

        consulta["costo_total_estimado_usd"] = round(
            consulta["costo_generacion_usd"]
            + consulta["costo_embedding_usd"],
            10
        )

    latencias = [
        c["latencia_ms"] for c in completas
    ]

    costos = [
        c["costo_total_estimado_usd"]
        for c in completas
    ]

    resumen = {
        "fecha": str(date.today()),
        "consultas_registradas": len(consultas),
        "consultas_evaluadas": len(completas),
        "consultas_excluidas": (
            len(consultas) - len(completas)
        ),
        "latencia_promedio_ms": round(
            mean(latencias), 2
        ),
        "latencia_mediana_ms": round(
            median(latencias), 2
        ),
        "latencia_minima_ms": min(latencias),
        "latencia_maxima_ms": max(latencias),
        "tokens_entrada_promedio": round(
            mean(c["input_tokens"] for c in completas), 2
        ),
        "tokens_salida_promedio": round(
            mean(c["output_tokens"] for c in completas), 2
        ),
        "costo_promedio_usd": round(
            mean(costos), 10
        ),
        "costo_total_usd": round(
            sum(costos), 10
        )
    }

    reporte = {
        "resumen": resumen,
        "consultas": completas
    }

    RUTA_REPORTE.write_text(
        json.dumps(
            reporte,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("--- REPORTE DE RENDIMIENTO PROJECTPULSE ---")

    print(
        "Consultas registradas:",
        resumen["consultas_registradas"]
    )

    print(
        "Consultas evaluadas:",
        resumen["consultas_evaluadas"]
    )

    print(
        "Consultas excluidas:",
        resumen["consultas_excluidas"]
    )

    print(
        f"Latencia promedio: "
        f"{resumen['latencia_promedio_ms']:.2f} ms"
    )

    print(
        f"Latencia mediana: "
        f"{resumen['latencia_mediana_ms']:.2f} ms"
    )

    print(
        f"Latencia minima: "
        f"{resumen['latencia_minima_ms']:.2f} ms"
    )

    print(
        f"Latencia maxima: "
        f"{resumen['latencia_maxima_ms']:.2f} ms"
    )

    print(
        f"Costo promedio: "
        f"${resumen['costo_promedio_usd']:.8f} USD"
    )

    print(
        f"Costo total estimado: "
        f"${resumen['costo_total_usd']:.8f} USD"
    )

    print("\nReporte guardado en:", RUTA_REPORTE.name)


if __name__ == "__main__":
    generar_reporte()