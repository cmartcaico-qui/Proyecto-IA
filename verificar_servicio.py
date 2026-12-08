from fastapi.testclient import TestClient

from servicio.main import app
from servicio.compromisos import cargar_compromisos


def verificar(cliente):

    consulta = cliente.post(
        "/consultas",
        json={
            "pregunta": (
                "¿Cuál es el estado del informe de avance "
                "del programa de prueba?"
            )
        }
    )

    datos = consulta.json()

    compromisos = cliente.get(
        "/compromisos",
        params={"fecha_referencia": "2026-12-01"}
    )

    registros = compromisos.json()

    abstencion = cliente.post(
        "/consultas",
        json={
            "pregunta": (
                "¿Cuál es el presupuesto de infraestructura "
                "del programa de prueba para 2028?"
            )
        }
    )

    sin_evidencia = abstencion.json()

    alertas = {
        c["id"]: c["alerta"]
        for c in registros
    }

    datos_originales = cargar_compromisos()

    registros_sin_alerta = [
        {
            clave: valor
            for clave, valor in c.items()
            if clave != "alerta"
        }
        for c in registros
    ]

    return [
        (
            "DOC",
            "Documentación automática",
            cliente.get("/docs").status_code == 200
            and cliente.get("/openapi.json").status_code == 200
        ),
        (
            "CA-01",
            "Consulta HTTP con respuesta estructurada",
            consulta.status_code == 200
            and isinstance(datos.get("respuesta"), str)
            and isinstance(datos.get("fuentes"), list)
        ),
        (
            "CA-02",
            "Respuesta respaldada por fuente documental",
            consulta.status_code == 200
            and (
                "27/11/2026" in datos.get("respuesta", "")
                or "27 de noviembre de 2026"
                in datos.get("respuesta", "").lower()
            )
            and "informe_avance_01.txt"
            in datos.get("fuentes", [])
        ),
        (
            "CA-03",
            "Identificación de compromisos registrados",
            compromisos.status_code == 200
            and len(registros) == 4
            and registros_sin_alerta == datos_originales
        ),
        (
            "CA-04",
            "Abstención ante ausencia de evidencia",
            abstencion.status_code == 200
            and sin_evidencia.get("respuesta") == (
                "No se dispone de información suficiente "
                "en los documentos consultados."
            )
            and sin_evidencia.get("fuentes") == []
        ),
        (
            "CA-05",
            "Clasificación de vencimientos",
            compromisos.status_code == 200
            and alertas == {
                "COMP-001": "vencido",
                "COMP-002": "por_vencer",
                "COMP-003": "por_vencer",
                "COMP-004": "completado"
            }
        )
    ]


def main():

    print("=== VERIFICACIÓN DEL SERVICIO PROJECTPULSE ===")
    print("Actividad práctica - Bloque 35\n")

    with TestClient(app) as cliente:
        resultados = verificar(cliente)

    aprobados = 0

    for codigo, descripcion, cumple in resultados:

        estado = "PASA" if cumple else "FALLA"

        print(f"{estado} | {codigo} | {descripcion}")

        if cumple:
            aprobados += 1

    total = len(resultados)

    print("\n=== RESUMEN ===")
    print(f"Comprobaciones cumplidas: {aprobados}/{total}")

    return 0 if aprobados == total else 1


if __name__ == "__main__":
    raise SystemExit(main())