def ajustar_parametros(varianza_carga, probabilidad_mutacion_actual):
    nueva_probabilidad = probabilidad_mutacion_actual

    if varianza_carga > 10:
        nueva_probabilidad = min(0.30, probabilidad_mutacion_actual + 0.05)

    return {
        "probabilidad_mutacion": nueva_probabilidad,
        "motivo": "Ajuste realizado segun el nivel de desequilibrio en la carga de trabajo."
    }
