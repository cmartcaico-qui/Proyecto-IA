# Ground Truth de ProjectPulse
# Identificadores reales del ndice Chroma

FRAGMENTOS = {
    "F1": "8fb5ca8df09e8e2b5ee88d783e9b9346d44a21cc31c7f2cca27f65f4f4d05cfa",
    "F2": "03edcc4326dc2daaf2ce3e14a2f84f3d1532306ee41ab5dd02fc0a2697e20d91",
    "F3": "392238ffb81b1dab4ec1e31ff5ce0acb58e33d3c332e6f49db8e1404c5acd2f5",
    "F4": "4c0f4aa395e6ec9aa61bf402fceae255d81efab7ac346587880c5c66a68f4be7",
    "F5": "83e50feca8ada040e3a96f781e0ae3246bd6c65e286d0aace2da08cf1af01c0d",
    "F6": "5388426023b9b65d632f4068c178d4e0bf940a53b625a6958fe8184a116d3c95",
    "F7": "6f980ebcec9de70afb3f5bad3ccf43476413c194c86423d58403358c1fd1392a",
    "F8": "5a1278cf877637b20f84c1a569c5dcbb7ca5d72b3cc4c72b8d991b3a299d38ae",
    "F9": "0dd3b54536743145a8a0ba3718c7db01c771c5d3aae6852c2839ef549b9d1364",
    "F10": "3e2d6a651bad09962eb08d2941ae3132fba8920e5dfcf9e65030229bbf4c8996"
}

casos_evaluacion = [
    {
        "id": "P01",
        "pregunta": (
            "¿Cuál es el estado más reciente "
            "del informe de avance?"
        ),
        "ids_relevantes": {
            FRAGMENTOS["F9"]
        },
        "respuesta_esperada": (
            "Entregado por el equipo académico "
            "el 27 de noviembre de 2026."
        )
    },
    {
        "id": "P02",
        "pregunta": (
            "¿Cuál es el estado actual "
            "de los registros de asistencia?"
        ),
        "ids_relevantes": {
            FRAGMENTOS["F4"],
            FRAGMENTOS["F9"]
        },
        "respuesta_esperada": (
            "Registros actualizados por el equipo "
            "de operaciones el 26 de noviembre de 2026."
        )
    },
    {
        "id": "P03",
        "pregunta": "¿Qué compromisos continúan pendientes?",
        "ids_relevantes": {
            FRAGMENTOS["F2"],
            FRAGMENTOS["F6"],
            FRAGMENTOS["F9"],
            FRAGMENTOS["F10"]
        },
        "respuesta_esperada": (
            "Validación de la nómina de certificación, "
            "planificación de la ceremonia y revisión "
            "de actividades CORE pendientes."
        )
    },
    {
        "id": "P04",
        "pregunta": "¿Qué riesgos podrían afectar la certificación?",
        "ids_relevantes": {
            FRAGMENTOS["F3"],
            FRAGMENTOS["F4"],
            FRAGMENTOS["F7"],
            FRAGMENTOS["F9"]
        },
        "respuesta_esperada": (
            "Las actividades CORE pendientes constituyen "
            "un riesgo vigente. El riesgo relacionado "
            "con los registros de asistencia fue resuelto."
        )
    },
    {
        "id": "P05",
        "pregunta": "¿Cuál es la asistencia promedio del programa?",
        "ids_relevantes": {
            FRAGMENTOS["F8"]
        },
        "respuesta_esperada": "82%."
    },
    {
        "id": "P06",
        "pregunta": "¿Quién debe revisar las actividades CORE pendientes?",
        "ids_relevantes": {
            FRAGMENTOS["F6"]
        },
        "respuesta_esperada": "El equipo de instrucción."
    },
    {
        "id": "P07",
        "pregunta": "¿Cuál es el presupuesto total del proyecto?",
        "ids_relevantes": set(),
        "respuesta_esperada": (
            "No se dispone de información suficiente "
            "en los documentos consultados."
        )
    },
    {
        "id": "P08",
        "pregunta": (
            "¿Todos los compromisos del programa "
            "se encuentran completados?"
        ),
        "ids_relevantes": {
            FRAGMENTOS["F2"],
            FRAGMENTOS["F4"],
            FRAGMENTOS["F6"],
            FRAGMENTOS["F9"],
            FRAGMENTOS["F10"]
        },
        "respuesta_esperada": (
            "No. Existen tres compromisos pendientes "
            "y dos compromisos completados."
        )
    }
]

if __name__ == "__main__":

    print("--- CASOS DE EVALUACION PROJECTPULSE ---")

    for caso in casos_evaluacion:
        print("\nID:", caso["id"])
        print("Pregunta:", caso["pregunta"])
        print(
            "Fragmentos relevantes:",
            len(caso["ids_relevantes"])
        )
        print(
            "Respuesta esperada:",
            caso["respuesta_esperada"]
        )

    print("\nTotal de casos:", len(casos_evaluacion))