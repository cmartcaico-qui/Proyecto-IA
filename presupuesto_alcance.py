# Presupuesto de alcance - ProjectPulse

FACTOR_NOVEDAD = 1.5
HORAS_DISPONIBLES = 33
RESERVA_PRUEBAS_DOCS = 0.30
MARGEN_IMPREVISTOS = 0.20

CAPAS_OBLIGATORIAS = {"api", "rag", "contenedor"}

funcionalidades = [
    {
        "id": "RF-01",
        "nombre": "API de consultas con FastAPI",
        "horas": 3,
        "capa": "api",
        "tipo": "imprescindible",
        "novedad": False,
        "sistema_real": False
    },
    {
        "id": "RF-02",
        "nombre": "Citación de fuentes documentales",
        "horas": 1,
        "capa": "rag",
        "tipo": "imprescindible",
        "novedad": False,
        "sistema_real": False
    },
    {
        "id": "RF-03",
        "nombre": "Identificación de compromisos",
        "horas": 3,
        "capa": "otra",
        "tipo": "imprescindible",
        "novedad": False,
        "sistema_real": False
    },
    {
        "id": "RF-04",
        "nombre": "Abstención ante falta de evidencia",
        "horas": 1,
        "capa": "rag",
        "tipo": "imprescindible",
        "novedad": False,
        "sistema_real": False
    },
    {
        "id": "RF-05",
        "nombre": "Clasificación de vencimientos",
        "horas": 2,
        "capa": "otra",
        "tipo": "imprescindible",
        "novedad": False,
        "sistema_real": False
    },
    {
        "id": "RF-06",
        "nombre": "Cálculo de indicadores académicos",
        "horas": 3,
        "capa": "otra",
        "tipo": "deseable",
        "novedad": False,
        "sistema_real": False
    },
    {
        "id": "RF-07",
        "nombre": "Comparación de avances",
        "horas": 3,
        "capa": "otra",
        "tipo": "deseable",
        "novedad": False,
        "sistema_real": False
    },
    {
        "id": "RF-08",
        "nombre": "Generación de actas e informes",
        "horas": 4,
        "capa": "otra",
        "tipo": "deseable",
        "novedad": False,
        "sistema_real": False
    },
    {
        "id": "RF-09",
        "nombre": "Supervisión de acciones operativas",
        "horas": 3,
        "capa": "otra",
        "tipo": "deseable",
        "novedad": False,
        "sistema_real": False
    },
    {
        "id": "RF-10",
        "nombre": "Integración Drive, Gmail y Slack",
        "horas": 8,
        "capa": "otra",
        "tipo": "posterior",
        "novedad": True,
        "sistema_real": True
    },
    {
        "id": "RF-11",
        "nombre": "Extracción de acuerdos desde grabaciones",
        "horas": 6,
        "capa": "otra",
        "tipo": "posterior",
        "novedad": True,
        "sistema_real": False
    },
    {
        "id": "RF-12",
        "nombre": "Gestión administrativa y contractual",
        "horas": 8,
        "capa": "otra",
        "tipo": "posterior",
        "novedad": False,
        "sistema_real": True
    },
    {
        "id": "RF-13",
        "nombre": "Registro de ideas por audio",
        "horas": 4,
        "capa": "otra",
        "tipo": "posterior",
        "novedad": True,
        "sistema_real": False
    },
    {
        "id": "RF-14",
        "nombre": "Dashboard de seguimiento",
        "horas": 6,
        "capa": "otra",
        "tipo": "posterior",
        "novedad": True,
        "sistema_real": False
    },
    {
        "id": "RNF-05",
        "nombre": "Empaquetado con Docker",
        "horas": 3,
        "capa": "contenedor",
        "tipo": "imprescindible",
        "novedad": True,
        "sistema_real": False
    }
]

def horas_reales(f):
    return f["horas"] * (FACTOR_NOVEDAD if f["novedad"] else 1)

def presupuesto():
    neto = 1 - RESERVA_PRUEBAS_DOCS - MARGEN_IMPREVISTOS
    return round(HORAS_DISPONIBLES * neto, 2)

def recortar(lista):
    limite = presupuesto()
    usado = 0.0
    dentro, fuera = [], []

    orden = sorted(
        lista,
        key=lambda f: (
            f["tipo"] != "imprescindible",
            horas_reales(f)
        )
    )

    for f in orden:
        h = horas_reales(f)

        if f["sistema_real"]:
            fuera.append(
                (f, "Requiere datos o sistemas reales")
            )

        elif f["tipo"] == "posterior":
            fuera.append(
                (f, "Etapa posterior")
            )

        elif usado + h <= limite:
            dentro.append(f)
            usado += h

        else:
            fuera.append(
                (f, "No cabe en el presupuesto")
            )

    return dentro, fuera, usado

def informe(lista):
    pedido = sum(horas_reales(f) for f in lista)
    dentro, fuera, usado = recortar(lista)

    print("=== PRESUPUESTO PROJECTPULSE ===")

    print(f"Horas disponibles: {HORAS_DISPONIBLES} h")

    print(
        f"Reserva pruebas, documentación y defensa: "
        f"{HORAS_DISPONIBLES * RESERVA_PRUEBAS_DOCS:.1f} h"
    )

    print(
        f"Margen de imprevistos: "
        f"{HORAS_DISPONIBLES * MARGEN_IMPREVISTOS:.1f} h"
    )

    print(f"Presupuesto de construcción: {presupuesto():.1f} h")
    print(f"Pedido total: {pedido:.1f} h")

    print(
        f"El pedido equivale a "
        f"{pedido / presupuesto():.1f} veces el presupuesto."
    )

    print(f"\n--- DENTRO DEL MVP ({usado:.1f} h) ---")

    for f in dentro:
        print(
            f"{f['id']}: {f['nombre']} "
            f"[{f['capa']}, {horas_reales(f):.1f} h]"
        )

    print("\n--- FUERA DEL MVP ---")

    for f, motivo in fuera:
        print(f"{f['id']}: {f['nombre']} -> {motivo}")

    print(f"\nHoras utilizadas: {usado:.1f} h")
    print(f"Horas restantes: {presupuesto() - usado:.1f} h")

    # Validar capas obligatorias
    faltantes = CAPAS_OBLIGATORIAS - {
        f["capa"] for f in dentro
    }

    if faltantes:
        print(
            "\nATENCIÓN: capas obligatorias sin cubrir:",
            ", ".join(sorted(faltantes))
        )
    else:
        print("\nLas tres capas obligatorias están cubiertas.")

    # Validar requerimientos imprescindibles
    imprescindibles_fuera = [
        f["id"]
        for f, motivo in fuera
        if f["tipo"] == "imprescindible"
    ]

    if imprescindibles_fuera:
        print(
            "\nADVERTENCIA: requisitos imprescindibles sin cubrir:",
            ", ".join(imprescindibles_fuera)
        )
    else:
        print("\nTodos los requisitos imprescindibles caben.")


if __name__ == "__main__":
    informe(funcionalidades)