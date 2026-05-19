from src.services.trace_manager import crear_traza


def evaluar_heuristicas(comunario, tarea, historial):
    bonificacion = 0
    penalizacion = 0
    trazas = []

    tipo_tarea = tarea.get("tipo_labor")
    habilidades = comunario.get("habilidades", [])

    if tipo_tarea in habilidades:
        bonificacion += 20
        trazas.append(
            crear_traza(
                "habilidad_especifica",
                "El comunario posee una habilidad relacionada con la tarea.",
                "+20"
            )
        )

    if tarea.get("urgencia") == "alta":
        bonificacion += 10
        trazas.append(
            crear_traza(
                "urgencia_alta",
                "La tarea tiene prioridad alta dentro del plan comunitario.",
                "+10"
            )
        )

    if historial.get("horas_deuda", 0) > 0:
        valor = historial.get("horas_deuda", 0) * 2.5
        bonificacion += valor
        trazas.append(
            crear_traza(
                "reciprocidad_historica",
                "El comunario tiene horas de ayni pendientes, por lo que puede compensar su deuda.",
                f"+{valor}"
            )
        )

    if historial.get("ausencia_injustificada_ultimo_ciclo", False):
        bonificacion += 15
        trazas.append(
            crear_traza(
                "compensacion_por_ausencia",
                "El comunario tuvo una ausencia injustificada en el ciclo anterior.",
                "+15"
            )
        )

    if not comunario.get("capacidad_laboral_plena", True):
        if tarea.get("esfuerzo_estimado_horas", 0) > 4:
            penalizacion += 150
            trazas.append(
                crear_traza(
                    "proteccion_carga_laboral",
                    "La tarea supera el tope recomendado para un comunario con capacidad laboral limitada.",
                    "-150"
                )
            )

    return {
        "bonificacion": bonificacion,
        "penalizacion": penalizacion,
        "trazas": trazas
    }
