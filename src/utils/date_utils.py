from datetime import datetime


def convertir_fecha(fecha_texto):
    return datetime.strptime(fecha_texto, "%Y-%m-%d")


def fecha_a_texto(fecha):
    return fecha.strftime("%Y-%m-%d")
