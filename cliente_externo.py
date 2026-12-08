import httpx2

from casos import CASOS, ejecutar_caso


BASE_URL = "http://127.0.0.1:8000"


def main():

    print("=== PRUEBAS HTTP EXTERNAS - PROJECTPULSE ===")
    print(f"Servicio: {BASE_URL}\n")

    aprobados = 0
    fallidos = 0

    with httpx2.Client(
        base_url=BASE_URL,
        timeout=60.0
    ) as cliente:

        for caso in CASOS:

            try:
                ok, estado, cuerpo = ejecutar_caso(
                    cliente,
                    caso
                )

                if ok:
                    aprobados += 1
                    resultado = "PASA"
                else:
                    fallidos += 1
                    resultado = "FALLA"

                print(
                    f"{resultado} | "
                    f"{caso['id']} | "
                    f"{caso['descripcion']} | "
                    f"HTTP esperado: {caso['estado']} | "
                    f"HTTP obtenido: {estado}"
                )

                if not ok:
                    print(f"Respuesta: {cuerpo}")

            except httpx2.RequestError as exc:

                fallidos += 1

                print(
                    f"FALLA | {caso['id']} | "
                    f"Error de conexión: {type(exc).__name__}"
                )

    print("\n=== RESUMEN ===")
    print(f"Total de casos: {len(CASOS)}")
    print(f"Aprobados: {aprobados}")
    print(f"Fallidos: {fallidos}")

    return 0 if fallidos == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())