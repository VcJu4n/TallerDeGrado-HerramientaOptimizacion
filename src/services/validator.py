def validar_comunarios(comunarios):
    errores = []

    for comunario in comunarios:
        if not comunario.get("id"):
            errores.append("Existe un comunario sin id.")

        if not comunario.get("nombre"):
            errores.append(f"El comunario {comunario.get('id')} no tiene nombre.")

        if comunario.get("horas_disponibles_semana", 0) < 0:
            errores.append(f"El comunario {comunario.get('id')} tiene horas negativas.")

        if "capacidad_laboral_plena" not in comunario:
            errores.append(f"El comunario {comunario.get('id')} no tiene capacidad laboral definida.")

    return errores


def validar_tareas(tareas):
    errores = []

    urgencias_validas = ["baja", "media", "alta"]

    for tarea in tareas:
        if not tarea.get("id"):
            errores.append("Existe una tarea sin id.")

        if not tarea.get("descripcion"):
            errores.append(f"La tarea {tarea.get('id')} no tiene descripcion.")

        if not tarea.get("tipo_labor"):
            errores.append(f"La tarea {tarea.get('id')} no tiene tipo de labor.")

        if tarea.get("urgencia") not in urgencias_validas:
            errores.append(f"La tarea {tarea.get('id')} tiene una urgencia invalida.")

        if tarea.get("esfuerzo_estimado_horas", 0) <= 0:
            errores.append(f"La tarea {tarea.get('id')} tiene esfuerzo invalido.")

    return errores


def validar_historial(historial, comunarios):
    errores = []
    ids_comunarios = {c["id"] for c in comunarios}

    for registro in historial:
        comunario_id = registro.get("comunario_id")

        if comunario_id not in ids_comunarios:
            errores.append(f"El historial contiene un comunario inexistente: {comunario_id}")

        if registro.get("horas_deuda", 0) < 0:
            errores.append(f"El comunario {comunario_id} tiene deuda negativa.")

        if registro.get("horas_aportadas", 0) < 0:
            errores.append(f"El comunario {comunario_id} tiene horas aportadas negativas.")

    return errores


def validar_datos(comunarios, tareas, historial):
    errores = []

    errores.extend(validar_comunarios(comunarios))
    errores.extend(validar_tareas(tareas))
    errores.extend(validar_historial(historial, comunarios))

    return errores
