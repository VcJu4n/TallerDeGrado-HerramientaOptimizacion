from flask import Blueprint, render_template, jsonify

from src.services.data_loader import cargar_datos_experimento
from src.services.validator import validar_datos
from src.optimizer.genetic_optimizer import optimizar_distribucion

ayni_bp = Blueprint("ayni", __name__)


@ayni_bp.route("/")
def inicio():
    comunarios, tareas, historial = cargar_datos_experimento()

    return render_template(
        "index.html",
        total_comunarios=len(comunarios),
        total_tareas=len(tareas),
        total_historial=len(historial)
    )


@ayni_bp.route("/comunarios")
def ver_comunarios():
    comunarios, tareas, historial = cargar_datos_experimento()

    return render_template(
        "comunarios.html",
        comunarios=comunarios
    )


@ayni_bp.route("/optimizar")
def optimizar():
    comunarios, tareas, historial = cargar_datos_experimento()
    errores = validar_datos(comunarios, tareas, historial)

    if errores:
        return render_template(
            "resultados.html",
            errores=errores,
            resultado=None
        )

    resultado = optimizar_distribucion(comunarios, tareas, historial)

    return render_template(
        "resultados.html",
        errores=[],
        resultado=resultado
    )


@ayni_bp.route("/api/optimizar")
def api_optimizar():
    comunarios, tareas, historial = cargar_datos_experimento()
    errores = validar_datos(comunarios, tareas, historial)

    if errores:
        return jsonify({
            "ok": False,
            "errores": errores
        }), 400

    resultado = optimizar_distribucion(comunarios, tareas, historial)

    return jsonify({
        "ok": True,
        "resultado": resultado
    })
