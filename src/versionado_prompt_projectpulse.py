from datetime import date
import difflib
import uuid

from logs_rag import generar_huella

from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

from registro_prompts import RegistroDePrompts, diff_prompts

from pathlib import Path

# PARTE B: SUPERVISIÓN HUMANA CON LANGGRAPH

class Estado(TypedDict):
    # Información compartida entre los nodos
    version_nueva: str
    aprobado: bool

def proponer_version(estado: Estado):
    # Registra qué versión del prompt queremos activar
    print(
        "Nodo: proponer_version, versión propuesta:",
        estado["version_nueva"]
    )

    return {}

def punto_supervision(estado: Estado):
    # Detiene el flujo hasta recibir una decisión humana
    decision = interrupt({
        "motivo": "Aprobar una nueva versión del prompt de ProjectPulse",
        "version_propuesta": estado["version_nueva"]
    })

    return {"aprobado": decision}

def desplegar(estado: Estado):

    registro = RegistroDePrompts()

    version = registro.revisar_version(
        nombre="prompt_rag_projectpulse",
        huella=estado["version_nueva"],
        aprobar=estado["aprobado"],
        revisor="Cecilia Martinez"
    )

    if estado["aprobado"]:
        print("Versión autorizada:", version["huella"])

    else:
        print("Versión rechazada:", version["huella"])
        print("Se mantiene la versión aprobada anterior.")

def nuevo_thread_id(prefijo="despliegue"):
    return f"{prefijo}-{uuid.uuid4().hex[:8]}"

def resolver(app, config, aprobar: bool):
    # Recuperamos el estado actual del proceso, la foto
    snapshot = app.get_state(config)

    # Verificamos que exista una aprobación pendiente
    if not snapshot.next:
        raise ValueError(
            "Este proceso no tiene ninguna aprobación pendiente"
        )

    # Reanudamos el flujo con la decisión humana
    return app.invoke(
        Command(resume=aprobar),
        config=config
    )

if __name__ == "__main__":

    nombre = "prompt_rag_projectpulse"
    registro = RegistroDePrompts()

    version_actual = registro.ultima_aprobada(nombre)

    if version_actual is None:
        raise RuntimeError("No existe una versión aprobada")

    print("--- VERSIONADO DE PROJECTPULSE ---")
    print("Versión activa:", version_actual["huella"])

    # Cargar una propuesta de modificación

    ruta = (
        Path(__file__).resolve().parent
        / "prompts"
        / "projectpulse_v3.txt"
    )

    texto_nuevo = ruta.read_text(encoding="utf-8")

    version_nueva = registro.registrar(
        nombre=nombre,
        texto=texto_nuevo,
        autor="Cecilia Martinez",
        nota="V3 - Identificación de responsables y fechas no informados"
    )

    if version_nueva["estado"] != "pendiente":
        print("Esta versión ya fue revisada.")
        raise SystemExit(0)

    print("Versión propuesta:", version_nueva["huella"])

    print("\n--- CAMBIOS PROPUESTOS ---")

    for linea in diff_prompts(
        version_actual["texto"],
        version_nueva["texto"]
    ):
        print(linea)

    # Construir el grafo

    grafo = StateGraph(Estado)

    grafo.add_node("proponer_version", proponer_version)
    grafo.add_node("punto_supervision", punto_supervision)
    grafo.add_node("desplegar", desplegar)

    grafo.add_edge(START, "proponer_version")
    grafo.add_edge("proponer_version", "punto_supervision")
    grafo.add_edge("punto_supervision", "desplegar")
    grafo.add_edge("desplegar", END)

    app = grafo.compile(
        checkpointer=InMemorySaver()
    )

    config = {
        "configurable": {
            "thread_id": nuevo_thread_id()
        }
    }

    # Iniciar el flujo

    app.invoke(
        {
            "version_nueva": version_nueva["huella"],
            "aprobado": False
        },
        config=config
    )

    # Comprobar la interrupción

    snapshot = app.get_state(config)

    print("\n--- SUPERVISIÓN HUMANA ---")
    print("Nodo pendiente:", snapshot.next)
    print("Interrupción:", snapshot.interrupts[0].value)

    # Solicitar una decisión humana

    decision = input(
        "\n¿Apruebas la nueva versión? (s/n): "
    ).strip().lower()

    while decision not in ("s", "n"):
        decision = input(
            "Ingresa s para aprobar o n para rechazar: "
        ).strip().lower()

    aprobar = decision == "s"

    # Reanudar el flujo

    resolver(app, config, aprobar)

    # Consultar la versión que queda activa

    registro = RegistroDePrompts()

    version_final = registro.ultima_aprobada(nombre)

    print("\n--- VERSIÓN ACTIVA FINAL ---")
    print("Huella:", version_final["huella"])
    print("Nota:", version_final["nota"])
    print("Estado:", version_final["estado"])