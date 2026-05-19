from app import app
from src.optimizer.genetic_optimizer import optimizar_distribucion
from src.services.data_loader import cargar_datos_experimento
from src.services.validator import validar_datos


def test_carga_datos_validos_del_experimento():
    comunarios, tareas, historial = cargar_datos_experimento()

    assert len(comunarios) == 10
    assert len(tareas) == 8
    assert len(historial) == 10
    assert validar_datos(comunarios, tareas, historial) == []


def test_optimiza_y_devuelve_plan_con_metricas():
    comunarios, tareas, historial = cargar_datos_experimento()

    resultado = optimizar_distribucion(comunarios, tareas, historial, tamano_poblacion=8, generaciones=5)

    assert len(resultado["plan"]) == len(tareas)
    assert "fitness_total" in resultado
    assert "varianza_carga" in resultado
    assert resultado["porcentaje_asignaciones_validas"] >= 0


def test_rutas_principales_responden():
    cliente = app.test_client()

    assert cliente.get("/").status_code == 200
    assert cliente.get("/comunarios").status_code == 200
    assert cliente.get("/optimizar").status_code == 200
    respuesta_api = cliente.get("/api/optimizar")

    assert respuesta_api.status_code == 200
    assert respuesta_api.get_json()["ok"] is True
