
# Presupuesto de alcance - ProjectPulse

HORAS_DISPONIBLES = 30
RESERVA_PRUEBAS_DOCS = 0.30
MARGEN_IMPREVISTOS = 0.20

funcionalidades = [
    # ID, descripción, horas adicionales, prioridad
    ("RF-01", "API de consultas con FastAPI", 3, "imprescindible"),
    ("RF-02", "Respuestas con fuentes", 1, "imprescindible"),
    ("RF-03", "Seguimiento de compromisos", 3, "imprescindible"),
    ("RF-04", "Abstención ante falta de evidencia", 1, "imprescindible"),
    ("RF-05", "Detección de vencimientos", 2, "imprescindible"),
    ("RF-06", "Procesamiento CSV de Analytics", 3, "deseable"),
    ("RF-07", "Comparación de avances", 3, "deseable"),
    ("RF-08", "Generación de actas e informes", 4, "deseable"),
    ("RF-09", "Supervisión de acciones operativas", 3, "deseable"),
    ("RF-10", "Integración Drive, Gmail y Slack", 8, "posterior"),
    ("RF-11", "Transcripción de reuniones", 6, "posterior"),
    ("RF-12", "Gestión administrativa y contractual", 8, "posterior"),
    ("RF-13", "Registro de ideas por audio", 4, "posterior"),
    ("RF-14", "Dashboard de seguimiento", 6, "posterior"),
    ("RNF-05", "Empaquetado con Docker", 3, "imprescindible"),
]


def presupuesto():
    neto = 1 - RESERVA_PRUEBAS_DOCS - MARGEN_IMPREVISTOS
    return round(HORAS_DISPONIBLES * neto, 2)


def seleccionar_funcionalidades():
    limite = presupuesto()
    seleccionadas = []
    fuera = []
    horas_utilizadas = 0

    for prioridad in ("imprescindible", "deseable", "posterior"):
        for funcionalidad in funcionalidades:
            identificador, nombre, horas, tipo = funcionalidad

            if tipo != prioridad:
                continue

            if tipo == "posterior":
                fuera.append(
                    (funcionalidad, "Etapa posterior")
                )
            elif horas_utilizadas + horas <= limite:
                seleccionadas.append(funcionalidad)
                horas_utilizadas += horas
            else:
                fuera.append(
                    (funcionalidad, "No cabe en el presupuesto")
                )

    return seleccionadas, fuera, horas_utilizadas


def informe():
    seleccionadas, fuera, horas_utilizadas = (
        seleccionar_funcionalidades()
    )

    print("=== PRESUPUESTO PROJECTPULSE ===")

    print(f"Horas disponibles: {HORAS_DISPONIBLES} h")
    print(
        f"Reserva pruebas y documentación: "
        f"{HORAS_DISPONIBLES * RESERVA_PRUEBAS_DOCS:.1f} h"
    )
    print(
        f"Margen de imprevistos: "
        f"{HORAS_DISPONIBLES * MARGEN_IMPREVISTOS:.1f} h"
    )
    print(f"Presupuesto de construcción: {presupuesto()} h")

    print("\n--- FUNCIONALIDADES SELECCIONADAS ---")

    for identificador, nombre, horas, tipo in seleccionadas:
        print(f"{identificador}: {nombre} ({horas} h)")

    print("\n--- FUNCIONALIDADES APLAZADAS ---")

    for funcionalidad, motivo in fuera:
        identificador, nombre, horas, tipo = funcionalidad
        print(f"{identificador}: {nombre} -> {motivo}")

    print(f"\nHoras utilizadas: {horas_utilizadas} h")
    print(
        f"Horas restantes: "
        f"{presupuesto() - horas_utilizadas:.1f} h"
    )

    imprescindibles_fuera = [
        funcionalidad[0]
        for funcionalidad, motivo in fuera
        if funcionalidad[3] == "imprescindible"
    ]

    if imprescindibles_fuera:
        print(
            "\nADVERTENCIA: requisitos imprescindibles sin cubrir:",
            imprescindibles_fuera
        )
    else:
        print("\nTodos los requisitos imprescindibles caben.")


if __name__ == "__main__":
    informe()
