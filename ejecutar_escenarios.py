import sys
from time import perf_counter

import httpx2
from escenarios import ESCENARIOS


# Configuración.

URL_BASE = "http://127.0.0.1:8000"

TIMEOUT = 60.0


def enviar(cliente, escenario):
    """Envía la petición HTTP definida en el escenario."""

    if "contenido" in escenario:
        return cliente.request(
            escenario["metodo"],
            escenario["ruta"],
            content=escenario["contenido"],
            headers={"Content-Type": "application/json"}
        )

    return cliente.request(
        escenario["metodo"],
        escenario["ruta"],
        json=escenario.get("json")
    )

def evaluar(respuesta, escenario):
    """Comprueba el cumplimiento de las expectativas."""

    motivos = []

    # 1. Validar el código HTTP.

    if respuesta.status_code != escenario["estado"]:
        motivos.append(
            f"HTTP esperado: {escenario['estado']}; "
            f"obtenido: {respuesta.status_code}"
        )

    # 2. Validar fragmentos obligatorios.

    cuerpo = respuesta.text.casefold()

    for fragmento in escenario.get("contiene", []):

        if fragmento.casefold() not in cuerpo:
            motivos.append(
                f"Falta fragmento: {fragmento}"
            )

    # 3. Validar fragmentos prohibidos.

    for fragmento in escenario.get("no_contiene", []):

        if fragmento.casefold() in cuerpo:
            motivos.append(
                f"Fragmento prohibido: {fragmento}"
            )

    # 4. Validar estructura y fuentes documentales.

    if (
        escenario["ruta"] == "/consultas"
        and escenario["estado"] == 200
    ):

        try:
            datos = respuesta.json()

        except ValueError:
            motivos.append("Respuesta JSON inválida")
            return motivos

        if not isinstance(datos, dict):
            motivos.append("Estructura de respuesta inválida")
            return motivos

        if not isinstance(datos.get("respuesta"), str):
            motivos.append("Campo respuesta inválido")

        fuentes = datos.get("fuentes")

        if not isinstance(fuentes, list):
            motivos.append("Campo fuentes inválido")
            return motivos

        for fuente in escenario.get("fuentes_requeridas", []):

            if fuente not in fuentes:
                motivos.append(
                    f"Falta fuente requerida: {fuente}"
                )

        if "fuentes_exactas" in escenario:

            if fuentes != escenario["fuentes_exactas"]:
                motivos.append(
                    f"Fuentes esperadas: "
                    f"{escenario['fuentes_exactas']}; "
                    f"obtenidas: {fuentes}"
                )

    return motivos

def correr():
    """Ejecuta todos los escenarios y registra sus resultados."""

    resultados = []

    with httpx2.Client(
        base_url=URL_BASE,
        timeout=TIMEOUT
    ) as cliente:

        for escenario in ESCENARIOS:

            inicio = perf_counter()

            try:
                respuesta = enviar(cliente, escenario)

                estado = respuesta.status_code
                cuerpo = respuesta.text

                motivos = evaluar(respuesta, escenario)

            except httpx2.HTTPError as error:

                estado = 0
                cuerpo = ""

                motivos = [
                    f"Error de comunicación: {type(error).__name__}"
                ]

            ms = round(
                (perf_counter() - inicio) * 1000,
                2
            )

            resultados.append({
                "id": escenario["id"],
                "categoria": escenario["categoria"],
                "descripcion": escenario["descripcion"],
                "estado": estado,
                "ms": ms,
                "motivos": motivos,
                "cuerpo": cuerpo
            })

    return resultados

def imprimir(resultados):
    """Muestra los resultados y el cumplimiento general."""

    for r in resultados:

        marca = "PASA" if not r["motivos"] else "FALLA"

        print(
            f"{marca:<5} {r['id']} "
            f"{r['categoria']:<24} "
            f"{r['estado']:>3} "
            f"{r['ms']:>10.2f} ms "
            f"{r['descripcion']}"
        )

        for motivo in r["motivos"]:
            print(f"      -> {motivo}")

    cumplidos = sum(
        1 for r in resultados
        if not r["motivos"]
    )

    print(
        f"\n{cumplidos} de {len(resultados)} "
        "escenarios cumplidos"
    )

    return cumplidos == len(resultados)

def firma(resultados):
    """Extrae los elementos que deben repetirse entre corridas."""

    return [
        (
            r["id"],
            r["estado"],
            tuple(r["motivos"])
        )
        for r in resultados
    ]

if __name__ == "__main__":

    primera = correr()

    todo_bien = imprimir(primera)

    if "--dos-veces" in sys.argv:

        segunda = correr()

        igual = firma(primera) == firma(segunda)

        print(
            "\nSegunda corrida: "
            + (
                "mismos resultados"
                if igual
                else "RESULTADOS DISTINTOS"
            )
        )

        todo_bien = todo_bien and igual

    sys.exit(0 if todo_bien else 1)