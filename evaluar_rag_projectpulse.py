import json

from datetime import datetime
from pathlib import Path
from statistics import mean
from time import perf_counter

import httpx2


# Configuración de la evaluación

BASE_DIR = Path(__file__).resolve().parent

URL_BASE = "http://127.0.0.1:8000"

RUTA_CASOS = BASE_DIR / "datos" / "evaluacion_rag.json"

CARPETA_EVIDENCIAS = BASE_DIR / "docs" / "evidencias_gate3"

UMBRAL_LATENCIA = 15
UMBRAL_APROBACION = 0.90
TIMEOUT = 60.0


def cargar_casos():

    with RUTA_CASOS.open(encoding="utf-8") as archivo:
        casos = json.load(archivo)

    if len(casos) != 10:
        raise ValueError(
            "La evaluación requiere exactamente 10 consultas."
        )

    if len({caso["id"] for caso in casos}) != 10:
        raise ValueError(
            "Los identificadores deben ser únicos."
        )

    return casos


def evaluar_consulta(cliente, caso):

    resultado = {
        "id": caso["id"],
        "pregunta": caso["pregunta"],
        "respuesta_esperada": caso["respuesta_esperada"],
        "fuente_esperada": caso["fuente_esperada"],
        "respuesta": None,
        "fuentes": [],
        "codigo_http": None,
        "latencia_segundos": None,
        "cumple_rendimiento": False,
        "cumple_fuente": False,
        "revision_factual": "pendiente",
        "error": None
    }

    inicio = perf_counter()

    try:

        respuesta = cliente.post(
            "/consultas",
            json={"pregunta": caso["pregunta"]}
        )

        latencia = perf_counter() - inicio

        resultado["latencia_segundos"] = round(
            latencia, 3
        )

        resultado["codigo_http"] = respuesta.status_code

        if respuesta.status_code != 200:

            resultado["error"] = (
                f"HTTP {respuesta.status_code}"
            )

            return resultado

        datos = respuesta.json()

        texto = datos["respuesta"]
        fuentes = datos["fuentes"]

        if not isinstance(texto, str):
            raise ValueError("Respuesta inválida.")

        if not isinstance(fuentes, list):
            raise ValueError("Fuentes inválidas.")

        resultado["respuesta"] = texto
        resultado["fuentes"] = fuentes

        # CA-06: rendimiento.

        resultado["cumple_rendimiento"] = (
            latencia < UMBRAL_LATENCIA
        )

        # CA-07: calidad documental.

        resultado["cumple_fuente"] = (
            caso["fuente_esperada"] in fuentes
        )

    except (httpx2.HTTPError, ValueError, KeyError, TypeError) as error:

        resultado["latencia_segundos"] = round(
            perf_counter() - inicio,
            3
        )

        resultado["error"] = type(error).__name__

    return resultado


def calcular_metricas(resultados):

    total = len(resultados)

    consultas_exitosas = sum(
        r["codigo_http"] == 200 and r["error"] is None
        for r in resultados
    )

    cumplen_rendimiento = sum(
        r["cumple_rendimiento"]
        for r in resultados
    )

    cumplen_fuente = sum(
        r["cumple_fuente"]
        for r in resultados
    )

    latencias = [
        r["latencia_segundos"]
        for r in resultados
        if r["latencia_segundos"] is not None
    ]

    porcentaje_rendimiento = (
        cumplen_rendimiento / total
    )

    porcentaje_fuentes = (
        cumplen_fuente / total
    )

    return {
        "total_consultas": total,
        "consultas_exitosas": consultas_exitosas,
        "latencia_promedio_segundos": round(
            mean(latencias), 3
        ),
        "latencia_minima_segundos": min(latencias),
        "latencia_maxima_segundos": max(latencias),
        "consultas_menores_15_segundos": cumplen_rendimiento,
        "porcentaje_rendimiento": round(
            porcentaje_rendimiento * 100, 2
        ),
        "consultas_con_fuente_correcta": cumplen_fuente,
        "porcentaje_fuentes_correctas": round(
            porcentaje_fuentes * 100, 2
        ),
        "CA-06": (
            "aprobado"
            if porcentaje_rendimiento >= UMBRAL_APROBACION
            else "no_aprobado"
        ),
        "CA-07": (
            "aprobado"
            if porcentaje_fuentes >= UMBRAL_APROBACION
            else "no_aprobado"
        )
    }


def mostrar_resultados(resultados, metricas):

    print("\n=== RESULTADOS DE EVALUACIÓN ===\n")

    for resultado in resultados:

        rendimiento = (
            "OK"
            if resultado["cumple_rendimiento"]
            else "FALLO"
        )

        fuente = (
            "OK"
            if resultado["cumple_fuente"]
            else "FALLO"
        )

        print(
            f"{resultado['id']} | "
            f"HTTP {resultado['codigo_http']} | "
            f"{resultado['latencia_segundos']} s | "
            f"Rendimiento: {rendimiento} | "
            f"Fuente: {fuente}"
        )

    print("\n=== MÉTRICAS GENERALES ===")

    print(
        "Consultas exitosas:",
        metricas["consultas_exitosas"],
        "/ 10"
    )

    print(
        "Latencia promedio:",
        metricas["latencia_promedio_segundos"],
        "s"
    )

    print(
        "Latencia mínima:",
        metricas["latencia_minima_segundos"],
        "s"
    )

    print(
        "Latencia máxima:",
        metricas["latencia_maxima_segundos"],
        "s"
    )

    print(
        "CA-06 - Rendimiento:",
        metricas["porcentaje_rendimiento"],
        "%",
        metricas["CA-06"]
    )

    print(
        "CA-07 - Fuentes correctas:",
        metricas["porcentaje_fuentes_correctas"],
        "%",
        metricas["CA-07"]
    )

    print(
        "\nRevisión factual humana: pendiente."
    )


def guardar_evidencia(resultados, metricas):

    CARPETA_EVIDENCIAS.mkdir(
        parents=True,
        exist_ok=True
    )

    fecha = datetime.now().astimezone()

    nombre = (
        "evaluacion_rag_"
        f"{fecha.strftime('%Y%m%d_%H%M%S_%f')}.json"
    )

    ruta = CARPETA_EVIDENCIAS / nombre

    evidencia = {
        "proyecto": "ProjectPulse",
        "fecha_ejecucion": fecha.isoformat(),
        "endpoint": "POST /consultas",
        "tipo_datos": "simulados",
        "criterios": ["CA-06", "CA-07"],
        "metricas": metricas,
        "resultados": resultados
    }

    with ruta.open("w", encoding="utf-8") as archivo:

        json.dump(
            evidencia,
            archivo,
            indent=4,
            ensure_ascii=False
        )

    print("\nEvidencia guardada en:")
    print(ruta)


def main():

    print("=== EVALUACIÓN RAG - PROJECTPULSE ===")

    casos = cargar_casos()
    resultados = []

    with httpx2.Client(
        base_url=URL_BASE,
        timeout=TIMEOUT
    ) as cliente:

        try:

            salud = cliente.get("/health")
            salud.raise_for_status()

            if salud.json() != {"estado": "ok"}:
                raise ValueError("Servicio no disponible.")

        except (httpx2.HTTPError, ValueError):

            print(
                "ERROR: ProjectPulse no está disponible."
            )

            print(
                "Comprueba que Uvicorn esté activo."
            )

            return 1

        for caso in casos:

            print(f"Evaluando {caso['id']}...")

            resultado = evaluar_consulta(
                cliente,
                caso
            )

            resultados.append(resultado)

    metricas = calcular_metricas(resultados)

    mostrar_resultados(resultados, metricas)

    guardar_evidencia(resultados, metricas)

    aprobado = (
        metricas["CA-06"] == "aprobado"
        and metricas["CA-07"] == "aprobado"
    )

    return 0 if aprobado else 1


if __name__ == "__main__":
    raise SystemExit(main())