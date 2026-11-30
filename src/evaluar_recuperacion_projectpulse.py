from pathlib import Path
from datetime import date
import json

from rag_indexer import cargar_vectorstore

from evaluador_rag import (
    evaluar_recuperacion,
    promediar
)

from casos_evaluacion_projectpulse import (
    casos_evaluacion,
    FRAGMENTOS
)

BASE_DIR = Path(__file__).resolve().parent

CARPETA_DB = BASE_DIR / "vectorstore_projectpulse"

VALORES_K = [3, 5, 7, 10]

def ejecutar_evaluacion():

    vs = cargar_vectorstore(str(CARPETA_DB))

    # Verificar que los IDs de referencia existen

    ids_existentes = set(vs.get()["ids"])

    ids_esperados = set(FRAGMENTOS.values())

    if not ids_esperados.issubset(ids_existentes):
        raise RuntimeError(
            "Los IDs de evaluacion no coinciden "
            "con el indice actual."
        )

    # Separar consultas con evidencia documental

    casos_con_evidencia = [
        caso for caso in casos_evaluacion
        if caso["ids_relevantes"]
    ]

    resumen = []
    detalle = []

    print("--- EVALUACION RAG PROJECTPULSE ---")
    print("Total de chunks:", len(ids_existentes))
    print("Casos de recuperacion:", len(casos_con_evidencia))
    print("Chunk size: 350")
    print("Chunk overlap: 50")

    for k in VALORES_K:

        print("\n" + "=" * 60)
        print("CONFIGURACION K =", k)

        retriever = vs.as_retriever(
            search_kwargs={"k": k}
        )

        resultados = evaluar_recuperacion(
            retriever,
            casos_con_evidencia,
            k
        )

        for caso, resultado in zip(
            casos_con_evidencia,
            resultados
        ):

            print("\nCaso:", caso["id"])
            print("Pregunta:", resultado["pregunta"])
            print(f"Precision: {resultado['precision']:.3f}")
            print(f"Recall: {resultado['recall']:.3f}")
            print(f"F1: {resultado['f1']:.3f}")

            detalle.append({
                "k": k,
                "caso": caso["id"],
                **resultado,
                "ids_relevantes": sorted(
                    caso["ids_relevantes"]
                )
            })

        precision = promediar(
            r["precision"] for r in resultados
        )

        recall = promediar(
            r["recall"] for r in resultados
        )

        f1 = promediar(
            r["f1"] for r in resultados
        )

        resumen.append({
            "k": k,
            "precision": precision,
            "recall": recall,
            "f1": f1
        })

    # Mostrar comparacion final

    print("\n--- COMPARACION FINAL ---")

    print(f"{'K':<5}{'Precision':<15}{'Recall':<15}{'F1':<15}")

    for r in resumen:

        print(
            f"{r['k']:<5}"
            f"{r['precision']:<15.3f}"
            f"{r['recall']:<15.3f}"
            f"{r['f1']:<15.3f}"
        )

    # Guardar evidencia de la evaluación

    reporte = {
        "fecha": str(date.today()),
        "corpus": "ProjectPulse",
        "total_chunks": len(ids_existentes),
        "chunk_size": 350,
        "chunk_overlap": 50,
        "total_casos": len(casos_con_evidencia),
        "resumen": resumen,
        "detalle": detalle
    }

    ruta = BASE_DIR / "resultados_recuperacion_projectpulse.json"

    ruta.write_text(
        json.dumps(
            reporte,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("\nReporte guardado en:", ruta.name)


if __name__ == "__main__":
    ejecutar_evaluacion()