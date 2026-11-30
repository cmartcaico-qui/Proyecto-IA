import json
import uuid

from logs_rag import RUTA_LOGS

from servicio_rag import responder_consulta

# Generar un dato ficticio y único para la prueba

dato_prueba = f"PRIVADO-{uuid.uuid4().hex}"

pregunta = (
    "¿Cuál es el presupuesto total del proyecto? "
    f"Referencia privada de prueba: {dato_prueba}"
)

# Ejecutar una consulta real

resultado = responder_consulta(pregunta)

# Leer los registros generados

contenido = RUTA_LOGS.read_text(encoding="utf-8")

eventos = [
    json.loads(linea)
    for linea in contenido.splitlines()
    if linea.strip()
]

# Identificar la última consulta

trace_id = eventos[-1]["trace_id"]

eventos_consulta = [
    evento for evento in eventos
    if evento["trace_id"] == trace_id
]

texto_eventos = json.dumps(
    eventos_consulta,
    ensure_ascii=False
)

# Comprobar privacidad

assert dato_prueba not in contenido, (
    "Se encontro el dato privado en los logs"
)

assert pregunta not in texto_eventos, (
    "Se encontro la pregunta completa en los logs"
)

assert resultado["respuesta"] not in texto_eventos, (
    "Se encontro la respuesta completa en los logs"
)

assert eventos_consulta[0]["msg"] == "consulta_inicio"

assert eventos_consulta[-1]["msg"] == "consulta_fin"

print("\n--- PRUEBA DE PRIVACIDAD ---")

print("Trace ID:", trace_id)
print("Eventos registrados:", len(eventos_consulta))
print("Dato privado no almacenado: OK")
print("Pregunta completa no almacenada: OK")
print("Respuesta completa no almacenada: OK")
print("Correlacion de eventos: OK")

print("\nPrueba de privacidad superada.")