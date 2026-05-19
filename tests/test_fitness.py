from src.optimizer.fitness_calculator import evaluar_asignacion


def test_marca_inviable_si_la_tarea_supera_horas_disponibles():
    comunario = {
        "id": "COM-001",
        "nombre": "Juan Perez",
        "capacidad_laboral_plena": True,
        "horas_disponibles_semana": 2,
        "habilidades": ["siembra"],
    }
    tarea = {
        "id": "TAR-001",
        "descripcion": "Preparacion de terreno",
        "tipo_labor": "siembra",
        "urgencia": "media",
        "esfuerzo_estimado_horas": 5,
    }

    resultado = evaluar_asignacion(comunario, tarea, {})

    assert resultado["viable"] is False
    assert resultado["fitness"] == -9999


def test_penaliza_capacidad_laboral_limitada_con_tarea_mayor_a_cuatro_horas():
    comunario = {
        "id": "COM-002",
        "nombre": "Pedro Mamani",
        "capacidad_laboral_plena": False,
        "horas_disponibles_semana": 8,
        "habilidades": ["organizacion"],
    }
    tarea = {
        "id": "TAR-002",
        "descripcion": "Organizacion comunal",
        "tipo_labor": "organizacion",
        "urgencia": "baja",
        "esfuerzo_estimado_horas": 5,
    }

    resultado = evaluar_asignacion(comunario, tarea, {})

    assert resultado["viable"] is False
    assert any(traza["regla"] == "proteccion_carga_laboral" for traza in resultado["trazas"])
