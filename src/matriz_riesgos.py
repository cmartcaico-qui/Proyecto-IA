def puntaje_riesgo(probabilidad, impacto):
    return probabilidad * impacto


def categoria_riesgo(puntaje):
    if puntaje >= 15:
        return "CRITICO"

    if puntaje >= 9:
        return "ALTO"

    if puntaje >= 4:
        return "MEDIO"

    return "BAJO"

mis_riesgos = [
    {
        "id": "R1",
        "riesgo": "Inyeccion de instrucciones maliciosas en documentos recuperados por RAG",
        "probabilidad": 4,
        "impacto": 4,
        "mitigacion": (
            "Filtro de patrones sospechosos antes de enviar "
            "el contexto al modelo y reglas de seguridad "
            "en el prompt de sistema."
        ),
        "estado_control": "PROBADO",
        "evidencia": (
            "prevencion_prompt_inyeccion.py y "
            "probar_seguridad_projectpulse.py"
        )
    },
    {
        "id": "R2",
        "riesgo": "Respuestas sobre compromisos sin respaldo en los documentos",
        "probabilidad": 3,
        "impacto": 4,
        "mitigacion": (
            "Exigir citas, validar referencias y reconocer "
            "cuando la evidencia documental es insuficiente."
        ),
        "estado_control": "IMPLEMENTADO",
        "evidencia": "servicio_rag.py"
    },
    {
        "id": "R3",
        "riesgo": "Exposicion de datos personales contenidos en documentos academicos",
        "probabilidad": 3,
        "impacto": 5,
        "mitigacion": (
            "Logs estructurados sin preguntas, respuestas "
            "ni documentos completos. Registro de huellas "
            "y metadatos tecnicos. Prueba de privacidad "
            "con datos ficticios. Revision de datos sensibles "
            "antes de indexarlos o compartirlos."
        ),
        "estado_control": "PARCIALMENTE IMPLEMENTADO",
        "evidencia": (
            "logs_rag.py, servicio_rag.py, "
            "probar_privacidad_projectpulse.py y "
            "logs_projectpulse.jsonl. "
            "Prueba de privacidad de logs superada."
        )
    },
    {
        "id": "R4",
        "riesgo": "Activacion de una nueva version del prompt sin autorizacion",
        "probabilidad": 2,
        "impacto": 4,
        "mitigacion": (
            "Registro persistente de versiones, aprobacion humana "
            "mediante LangGraph y uso exclusivo de prompts aprobados."
        ),
        "estado_control": "PROBADO",
        "evidencia": (
            "registro_prompts.py, "
            "versionado_prompt_projectpulse.py y "
            "prompts/registro_versiones.json"
        )
    },
    {
        "id": "R5",
        "riesgo": "Fechas o responsables incorrectos en informes de seguimiento",
        "probabilidad": 3,
        "impacto": 4,
        "mitigacion": (
            "Priorizar evidencia reciente, diferenciar fechas "
            "programadas de efectivas e identificar informacion "
            "no disponible. Validar humanamente los informes "
            "antes de distribuirlos."
        ),
        "estado_control": "PARCIALMENTE IMPLEMENTADO",
        "evidencia": (
            "servicio_rag.py y prompts/projectpulse_v3.txt"
        )
    }
]

# Calcular el puntaje y la categoría de cada riesgo
for r in mis_riesgos:
    r["puntaje"] = puntaje_riesgo(
        r["probabilidad"],
        r["impacto"]
    )

    r["categoria"] = categoria_riesgo(r["puntaje"])

# Mostrar los riesgos ordenados de mayor a menor
for r in sorted(mis_riesgos, key=lambda x: -x["puntaje"]):
    print(f"{r['categoria']:8} ({r['puntaje']:2}) - {r['riesgo']}")

def esta_en_el_limite(probabilidad, impacto):
    categoria_actual = categoria_riesgo(
        puntaje_riesgo(probabilidad, impacto)
    )

    vecinos = [
        (probabilidad + 1, impacto),
        (probabilidad - 1, impacto),
        (probabilidad, impacto + 1),
        (probabilidad, impacto - 1),
    ]

    for p2, i2 in vecinos:
        if not (1 <= p2 <= 5 and 1 <= i2 <= 5):
            continue

        if categoria_riesgo(puntaje_riesgo(p2, i2)) != categoria_actual:
            return True

    return False

# Identificar los riesgos que estan al límite
for r in mis_riesgos:
    r["al_limite"] = esta_en_el_limite(
        r["probabilidad"],
        r["impacto"]
    )

    if r["al_limite"]:
        print("Revisar con otra persona:", r["riesgo"])

# Puntos de supervisión para riesgos ALTOS y CRITICOS
puntos_supervision = {
    "Inyeccion de instrucciones maliciosas en documentos recuperados por RAG":
        "Descartar fragmentos sospechosos y solicitar revision humana antes de reincorporar el documento. Detener la generacion si no existe contexto seguro.",

    "Exposicion de datos personales contenidos en documentos academicos":
        "Solicitar revision humana antes de indexar documentos con datos personales o compartir informes que los contengan.",

    "Respuestas sobre compromisos sin respaldo en los documentos":
        "No presentar afirmaciones sin respaldo documental. Solicitar revision humana cuando la evidencia sea insuficiente.",

    "Fechas o responsables incorrectos en informes de seguimiento":
        "Solicitar validacion humana de fechas, responsables y estados antes de distribuir informes.",

    "Activacion de una nueva version del prompt sin autorizacion":
        "Interrumpir el flujo mediante LangGraph y solicitar aprobacion humana antes de activar una nueva version."
}

print("\n--- PUNTOS DE SUPERVISIÓN ---")

for r in mis_riesgos:
    if r["categoria"] in ("ALTO", "CRITICO"):
        print("\nRiesgo:", r["riesgo"])
        print("Supervisión:", puntos_supervision[r["riesgo"]])

print("\n--- VALIDACIÓN DE LA MATRIZ ---")

for r in mis_riesgos:

    print("\nID:", r["id"])
    print("Riesgo:", r["riesgo"])
    print("Probabilidad:", r["probabilidad"])
    print("Impacto:", r["impacto"])
    print("Puntaje:", r["puntaje"])
    print("Categoría:", r["categoria"])
    print("Mitigación:", r["mitigacion"])
    print("Estado del control:", r["estado_control"])
    print("Evidencia:", r["evidencia"])

    if r["riesgo"] in puntos_supervision:
        print(
            "Punto de supervisión:",
            puntos_supervision[r["riesgo"]]
        )

# Validación automática de la matriz

print("\n--- VALIDACIÓN AUTOMÁTICA ---")

assert len(mis_riesgos) >= 5, (
    "La matriz debe contener al menos cinco riesgos"
)

ids = [r["id"] for r in mis_riesgos]

assert len(ids) == len(set(ids)), (
    "Existen identificadores duplicados"
)

for r in mis_riesgos:

    assert 1 <= r["probabilidad"] <= 5
    assert 1 <= r["impacto"] <= 5

    assert r["mitigacion"].strip(), (
        f"El riesgo {r['id']} no tiene mitigación"
    )

    if r["categoria"] in ("ALTO", "CRITICO"):

        assert puntos_supervision.get(
            r["riesgo"], ""
        ).strip(), (
            f"El riesgo {r['id']} no tiene supervisión"
        )

print("Total de riesgos:", len(mis_riesgos))
print("Identificadores únicos: OK")
print("Escala de probabilidad e impacto: OK")
print("Mitigaciones registradas: OK")
print("Supervisión de riesgos altos y críticos: OK")
print("Matriz de riesgos validada correctamente.")