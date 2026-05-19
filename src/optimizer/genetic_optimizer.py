import random
from src.optimizer.fitness_calculator import evaluar_asignacion, calcular_varianza_carga
from src.optimizer.adaptive_controller import ajustar_parametros
from src.services.trace_manager import crear_traza


def crear_individuo(comunarios, tareas):
    ids_comunarios = [comunario["id"] for comunario in comunarios]
    return [random.choice(ids_comunarios) for _ in tareas]


def cruzar_individuos(padre_1, padre_2):
    if len(padre_1) <= 1:
        return padre_1[:]

    punto = random.randint(1, len(padre_1) - 1)
    hijo = padre_1[:punto] + padre_2[punto:]
    return hijo


def mutar_individuo(individuo, comunarios, probabilidad_mutacion=0.10):
    ids_comunarios = [comunario["id"] for comunario in comunarios]
    mutado = individuo[:]

    for i in range(len(mutado)):
        if random.random() < probabilidad_mutacion:
            mutado[i] = random.choice(ids_comunarios)

    return mutado


def evaluar_individuo(individuo, comunarios, tareas, historial):
    mapa_comunarios = {comunario["id"]: comunario for comunario in comunarios}
    mapa_historial = {registro["comunario_id"]: registro for registro in historial}

    fitness_total = 0
    cargas = {comunario["id"]: 0 for comunario in comunarios}
    asignaciones = []

    for indice, comunario_id in enumerate(individuo):
        tarea = tareas[indice]
        comunario = mapa_comunarios[comunario_id]
        registro_historial = mapa_historial.get(
            comunario_id,
            {
                "horas_deuda": 0,
                "horas_aportadas": 0,
                "ausencia_injustificada_ultimo_ciclo": False
            }
        )

        resultado = evaluar_asignacion(comunario, tarea, registro_historial)
        fitness_total += resultado["fitness"]

        horas_tarea = tarea.get("esfuerzo_estimado_horas", 0)
        cargas[comunario_id] += horas_tarea

        asignaciones.append({
            "tarea_id": tarea["id"],
            "tarea": tarea["descripcion"],
            "tipo_labor": tarea["tipo_labor"],
            "urgencia": tarea["urgencia"],
            "fecha": tarea["fecha"],
            "horas": horas_tarea,
            "comunario_id": comunario["id"],
            "comunario": comunario["nombre"],
            "fitness": resultado["fitness"],
            "viable": resultado["viable"],
            "trazabilidad": resultado["trazas"]
        })

    trazas_generales = []

    for comunario in comunarios:
        comunario_id = comunario["id"]
        horas_asignadas = cargas[comunario_id]
        horas_disponibles = comunario.get("horas_disponibles_semana", 0)

        if horas_asignadas > horas_disponibles:
            penalizacion = (horas_asignadas - horas_disponibles) * 200
            fitness_total -= penalizacion
            trazas_generales.append(
                crear_traza(
                    "sobrecarga_general",
                    f"{comunario['nombre']} supera sus horas disponibles.",
                    f"-{penalizacion}"
                )
            )

        if not comunario.get("capacidad_laboral_plena", True) and horas_asignadas > 4:
            penalizacion = (horas_asignadas - 4) * 150
            fitness_total -= penalizacion
            trazas_generales.append(
                crear_traza(
                    "proteccion_social",
                    f"{comunario['nombre']} tiene capacidad limitada y supera el tope recomendado.",
                    f"-{penalizacion}"
                )
            )

    varianza = calcular_varianza_carga(cargas)
    fitness_total -= varianza

    return {
        "fitness_total": round(fitness_total, 2),
        "asignaciones": asignaciones,
        "cargas": cargas,
        "varianza_carga": varianza,
        "trazabilidad_general": trazas_generales
    }


def seleccionar_torneo(poblacion_evaluada, cantidad=3):
    muestra = random.sample(poblacion_evaluada, min(cantidad, len(poblacion_evaluada)))
    mejor = max(muestra, key=lambda item: item["evaluacion"]["fitness_total"])
    return mejor["individuo"]


def optimizar_distribucion(comunarios, tareas, historial, tamano_poblacion=30, generaciones=50):
    poblacion = [crear_individuo(comunarios, tareas) for _ in range(tamano_poblacion)]

    mejor_global = None
    probabilidad_mutacion = 0.10

    for generacion in range(generaciones):
        poblacion_evaluada = []

        for individuo in poblacion:
            evaluacion = evaluar_individuo(individuo, comunarios, tareas, historial)
            poblacion_evaluada.append({
                "individuo": individuo,
                "evaluacion": evaluacion
            })

        mejor_generacion = max(
            poblacion_evaluada,
            key=lambda item: item["evaluacion"]["fitness_total"]
        )

        if mejor_global is None:
            mejor_global = mejor_generacion
        elif mejor_generacion["evaluacion"]["fitness_total"] > mejor_global["evaluacion"]["fitness_total"]:
            mejor_global = mejor_generacion

        nueva_poblacion = []

        while len(nueva_poblacion) < tamano_poblacion:
            padre_1 = seleccionar_torneo(poblacion_evaluada)
            padre_2 = seleccionar_torneo(poblacion_evaluada)

            hijo = cruzar_individuos(padre_1, padre_2)
            hijo = mutar_individuo(hijo, comunarios, probabilidad_mutacion)

            nueva_poblacion.append(hijo)

        poblacion = nueva_poblacion
        ajuste = ajustar_parametros(
            mejor_generacion["evaluacion"]["varianza_carga"],
            probabilidad_mutacion
        )
        probabilidad_mutacion = ajuste["probabilidad_mutacion"]

    evaluacion_final = mejor_global["evaluacion"]

    total_asignaciones = len(evaluacion_final["asignaciones"])
    asignaciones_validas = sum(1 for a in evaluacion_final["asignaciones"] if a["viable"])

    porcentaje_validas = 0
    if total_asignaciones > 0:
        porcentaje_validas = round((asignaciones_validas / total_asignaciones) * 100, 2)

    return {
        "plan": evaluacion_final["asignaciones"],
        "fitness_total": evaluacion_final["fitness_total"],
        "cargas": evaluacion_final["cargas"],
        "varianza_carga": evaluacion_final["varianza_carga"],
        "porcentaje_asignaciones_validas": porcentaje_validas,
        "generaciones": generaciones,
        "tamano_poblacion": tamano_poblacion,
        "probabilidad_mutacion_final": probabilidad_mutacion,
        "trazabilidad_general": evaluacion_final["trazabilidad_general"]
    }
