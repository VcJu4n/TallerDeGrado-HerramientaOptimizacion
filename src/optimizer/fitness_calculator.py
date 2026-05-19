from src.optimizer.heuristics_engine import evaluar_heuristicas
from src.services.trace_manager import crear_traza


def evaluar_asignacion(comunario, tarea, historial):
    score_base = 100
    trazas = []

    horas_tarea = tarea.get("esfuerzo_estimado_horas", 0)
    horas_disponibles = comunario.get("horas_disponibles_semana", 0)

    if horas_tarea > horas_disponibles:
        trazas.append(
            crear_traza(
                "poda_inviable",
                "El esfuerzo de la tarea supera las horas disponibles del comunario.",
                "-9999"
            )
        )

        return {
            "viable": False,
            "fitness": -9999,
            "trazas": trazas
        }

    resultado_heuristicas = evaluar_heuristicas(comunario, tarea, historial)

    score = score_base
    score += resultado_heuristicas["bonificacion"]
    score -= resultado_heuristicas["penalizacion"]

    trazas.extend(resultado_heuristicas["trazas"])

    if score <= 0:
        viable = False
    else:
        viable = True

    return {
        "viable": viable,
        "fitness": round(score, 2),
        "trazas": trazas
    }


def calcular_varianza_carga(cargas):
    valores = list(cargas.values())

    if not valores:
        return 0

    promedio = sum(valores) / len(valores)
    varianza = sum((valor - promedio) ** 2 for valor in valores) / len(valores)

    return round(varianza, 2)
