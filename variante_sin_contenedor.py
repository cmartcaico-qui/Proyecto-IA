from presupuesto_alcance import funcionalidades, informe

sin_contenedor = [
    f for f in funcionalidades
    if f["id"] != "RNF-05"
]

informe(sin_contenedor)