from servicio_rag import responder_consulta
from casos_evaluacion_projectpulse import casos_evaluacion


def evaluar_rendimiento():

    print("--- EVALUACION DE RENDIMIENTO PROJECTPULSE ---")

    exitosas = 0
    errores = 0

    for caso in casos_evaluacion:

        print("\n" + "=" * 60)
        print("Caso:", caso["id"])
        print("Pregunta:", caso["pregunta"])

        try:

            resultado = responder_consulta(
                caso["pregunta"]
            )

            exitosas += 1

            print("Consulta finalizada correctamente")
            print("Referencias citadas:", len(resultado["fuentes"]))

        except Exception as error:

            errores += 1

            print("Tipo de error:", type(error).__name__)

    print("\n--- RESUMEN DE EJECUCION ---")
    print("Total de consultas:", len(casos_evaluacion))
    print("Consultas exitosas:", exitosas)
    print("Consultas con errores:", errores)


if __name__ == "__main__":
    evaluar_rendimiento()