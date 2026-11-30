from pathlib import Path
from datetime import date
import json

from servicio_rag import responder_consulta
from casos_evaluacion_projectpulse import casos_evaluacion

BASE_DIR = Path(__file__).resolve().parent

def ejecutar_evaluacion():

    resultados = []

    print("--- EVALUACIÓN DE RESPUESTAS PROJECTPULSE ---")

    for caso in casos_evaluacion:

        print("\n" + "=" * 60)
        print("Caso:", caso["id"])
        print("Pregunta:", caso["pregunta"])

        resultado = responder_consulta(
            caso["pregunta"]
        )

        tiene_citas = bool(resultado["fuentes"])

        abstencion_correcta = None

        if not caso["ids_relevantes"]:

            abstencion_correcta = (
                resultado["respuesta"].strip()
                == caso["respuesta_esperada"].strip()
                and not tiene_citas
            )

        registro = {
            "id": caso["id"],
            "pregunta": caso["pregunta"],
            "respuesta_esperada": caso["respuesta_esperada"],
            "respuesta_generada": resultado["respuesta"],
            "fuentes_citadas": resultado["fuentes"],
            "tiene_citas": tiene_citas,
            "abstencion_correcta": abstencion_correcta,
            "correccion_factual": None,
            "completitud": None,
            "citas_respaldadas": None
        }

        resultados.append(registro)

        print("\nRespuesta esperada:")
        print(caso["respuesta_esperada"])

        print("\nRespuesta generada:")
        print(resultado["respuesta"])

        print("\nFuentes citadas:")
        print(resultado["fuentes"])

        print("Tiene citas:", tiene_citas)

        if abstencion_correcta is not None:
            print(
                "Abstención correcta:",
                abstencion_correcta
            )

    casos_con_evidencia = [
        r for r in resultados
        if r["abstencion_correcta"] is None
    ]

    total_con_citas = sum(
        r["tiene_citas"]
        for r in casos_con_evidencia
    )

    cobertura_citas = (
        total_con_citas / len(casos_con_evidencia)
    )

    reporte = {
        "fecha": str(date.today()),
        "k": 5,
        "total_casos": len(resultados),
        "cobertura_citas": cobertura_citas,
        "resultados": resultados
    }

    ruta = (
        BASE_DIR
        / "resultados_respuestas_projectpulse.json"
    )

    ruta.write_text(
        json.dumps(
            reporte,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("\n--- RESUMEN ---")
    print("Total de consultas:", len(resultados))
    print("Consultas con evidencia:", len(casos_con_evidencia))
    print("Respuestas con citas:", total_con_citas)
    print(f"Cobertura de citas: {cobertura_citas:.1%}")

    print("\nReporte guardado en:", ruta.name)


if __name__ == "__main__":
    ejecutar_evaluacion()