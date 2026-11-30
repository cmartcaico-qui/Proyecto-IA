from pathlib import Path
from langchain_core.documents import Document
from rag_indexer import indexar_corpus, cargar_vectorstore

BASE_DIR = Path(__file__).resolve().parent

CARPETA_CORPUS = BASE_DIR / "corpus_projectpulse"
CARPETA_DB = BASE_DIR / "vectorstore_projectpulse"

# Cargar el índice persistido
vs = cargar_vectorstore(str(CARPETA_DB))

# Obtener los documentos ya están indexados
datos = vs.get()

fuentes_indexadas = {
    metadata["fuente"]
    for metadata in datos["metadatas"]
    if metadata and "fuente" in metadata
}

print("Chunks existentes:", len(datos["ids"]))
print("Fuentes indexadas:", sorted(fuentes_indexadas))

# Identificar documentos nuevos
documentos_nuevos = []

for archivo in sorted(CARPETA_CORPUS.glob("*.txt")):

    if archivo.name in fuentes_indexadas:
        print(f"Documento existente: {archivo.name}")
        continue

    contenido = archivo.read_text(encoding="utf-8")

    documentos_nuevos.append(
        Document(
            page_content=contenido,
            metadata={
                "fuente": archivo.name
            }
        )
    )

    print(f"Documento nuevo: {archivo.name}")

# Indexar únicamente documentos nuevos
if documentos_nuevos:

    vs = indexar_corpus(
        corpus=documentos_nuevos,
        persist_directory=str(CARPETA_DB),
        chunk_size=350,
        chunk_overlap=50,
        es_documento=True,
        ids_deterministas=True
    )

    print("\nÍndice actualizado correctamente.")

else:
    print("\nNo hay documentos nuevos para indexar.")

print("Documentos nuevos:", len(documentos_nuevos))
print("Total de chunks:", len(vs.get()["ids"]))