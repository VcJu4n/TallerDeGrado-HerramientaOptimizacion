import json
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def cargar_json(nombre_archivo):
    ruta = DATA_DIR / nombre_archivo

    with ruta.open(encoding="utf-8") as archivo:
        return json.load(archivo)


def cargar_datos_experimento():
    comunarios = cargar_json("comunarios.json")
    tareas = cargar_json("tareas.json")
    historial = cargar_json("historial_ayni.json")

    return comunarios, tareas, historial
