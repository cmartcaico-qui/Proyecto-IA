from pathlib import Path
from tempfile import TemporaryDirectory

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag_indexer import (
    indexar_corpus,
    cargar_vectorstore,
    generar_ids_chunks
)

from casos_evaluacion_projectpulse import FRAGMENTOS


BASE_DIR = Path(__file__).resolve().parent

CARPETA_CORPUS = BASE_DIR / "corpus_projectpulse"

CARPETA_DB = BASE_DIR / "vectorstore_projectpulse"


def probar_reproducibilidad():

    print("--- PRUEBA DE REPRODUCIBILIDAD PROJECTPULSE ---")

    # Cargar los documentos originales

    documentos = [
        Document(
            page_content=archivo.read_text(encoding="utf-8"),
            metadata={"fuente": archivo.name}
        )
        for archivo in sorted(CARPETA_CORPUS.glob("*.txt"))
    ]

    # Generar nuevamente los fragmentos

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=350,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documentos)

    ids_generados = set(
        generar_ids_chunks(chunks)
    )

    # Obtener los IDs del indice operativo

    vs_original = cargar_vectorstore(str(CARPETA_DB))

    ids_originales = set(
        vs_original.get()["ids"]
    )

    # Obtener los IDs del Ground Truth

    ids_ground_truth = set(FRAGMENTOS.values())

    # Comparar identificadores

    assert len(documentos) == 3
    assert len(chunks) == 10
    assert len(ids_generados) == len(chunks)

    assert ids_generados == ids_originales, (
        "Los IDs generados no coinciden con el indice"
    )

    assert ids_generados == ids_ground_truth, (
        "Los IDs generados no coinciden con el Ground Truth"
    )

    print("Documentos originales:", len(documentos))
    print("Fragmentos generados:", len(chunks))
    print("Identificadores unicos: OK")
    print("Coincidencia con indice operativo: OK")
    print("Coincidencia con Ground Truth: OK")

    print("\nPrueba de reproducibilidad superada.")


if __name__ == "__main__":
    probar_reproducibilidad()