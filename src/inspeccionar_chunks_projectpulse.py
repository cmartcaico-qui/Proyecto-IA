from pathlib import Path

from rag_indexer import cargar_vectorstore


CARPETA_DB = (
    Path(__file__).resolve().parent
    / "vectorstore_projectpulse"
)

vs = cargar_vectorstore(str(CARPETA_DB))

datos = vs.get()

print("--- FRAGMENTOS DE PROJECTPULSE ---")
print("Total de chunks:", len(datos["ids"]))

for numero, (identificador, documento, metadata) in enumerate(
    zip(
        datos["ids"],
        datos["documents"],
        datos["metadatas"]
    ),
    start=1
):

    print("\n" + "=" * 60)

    print("Fragmento:", numero)
    print("ID:", identificador)
    print("Fuente:", metadata.get("fuente", "Desconocida"))

    print("\nContenido:")
    print(documento)
