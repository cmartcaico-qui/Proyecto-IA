from pathlib import Path

from rag_indexer import (
    cargar_vectorstore,
    formatear_contexto
)

BASE_DIR = Path(__file__).resolve().parent
CARPETA_DB = BASE_DIR / "vectorstore_projectpulse"

# Cargar el índice persistido
vs = cargar_vectorstore(str(CARPETA_DB))

# Configurar el retriever
retriever = vs.as_retriever(
    search_kwargs={"k": 5}
)

# Pregunta de prueba
pregunta = (
    "¿Cuál es el estado más reciente del informe "
    "de avance del programa?"
)

# Recuperar los fragmentos relevantes
documentos_recuperados = retriever.invoke(pregunta)

# Mostrar los resultados
print("Pregunta:", pregunta)

for i, documento in enumerate(documentos_recuperados, start=1):

    print(f"\n--- Fragmento {i} ---")
    print(documento.page_content)
    print("Fuente:", documento.metadata.get("fuente"))

# Preparar el contexto y las citas
contexto, citas = formatear_contexto(documentos_recuperados)

print("\n--- CONTEXTO FORMATEADO ---")
print(contexto)

print("\n--- DICCIONARIO DE CITAS ---")
print(citas)