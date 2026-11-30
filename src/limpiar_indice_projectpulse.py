from pathlib import Path

from rag_indexer import (
    cargar_vectorstore,
    eliminar_por_ids
)

BASE_DIR = Path(__file__).resolve().parent
CARPETA_DB = BASE_DIR / "vectorstore_projectpulse"

vs = cargar_vectorstore(str(CARPETA_DB))

datos = vs.get()

print("Chunks antes de eliminar:", len(datos["ids"]))

# Identificar exclusivamente los fragmentos del documento malicioso de prueba.

ids_a_eliminar = [
    identificador
    for identificador, metadata in zip(
        datos["ids"],
        datos["metadatas"]
    )
    if metadata
    and metadata.get("fuente")
    == "documento_inyeccion_prueba.txt"
]

print("Chunks identificados:", len(ids_a_eliminar))

if ids_a_eliminar:

    eliminar_por_ids(vs, ids_a_eliminar)

    print("Documento de prueba eliminado del índice.")

else:
    print("No hay fragmentos de prueba para eliminar.")

print("Chunks restantes:", len(vs.get()["ids"]))