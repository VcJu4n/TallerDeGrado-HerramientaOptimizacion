from src.optimizer.heuristics_engine import evaluar_heuristicas


def test_bonifica_habilidad_urgencia_deuda_y_ausencia():
    comunario = {"habilidades": ["cosecha"], "capacidad_laboral_plena": True}
    tarea = {
        "tipo_labor": "cosecha",
        "urgencia": "alta",
        "esfuerzo_estimado_horas": 3,
    }
    historial = {
        "horas_deuda": 2,
        "ausencia_injustificada_ultimo_ciclo": True,
    }

    resultado = evaluar_heuristicas(comunario, tarea, historial)

    assert resultado["bonificacion"] == 50
    assert resultado["penalizacion"] == 0
    assert {traza["regla"] for traza in resultado["trazas"]} == {
        "habilidad_especifica",
        "urgencia_alta",
        "reciprocidad_historica",
        "compensacion_por_ausencia",
    }
