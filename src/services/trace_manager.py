def crear_traza(regla, descripcion, valor=None):
    traza = {
        "regla": regla,
        "descripcion": descripcion
    }

    if valor is not None:
        traza["valor"] = valor

    return traza


def resumen_trazabilidad(trazas):
    resumen = []

    for traza in trazas:
        texto = f"{traza.get('regla')}: {traza.get('descripcion')}"
        if "valor" in traza:
            texto += f" ({traza.get('valor')})"
        resumen.append(texto)

    return resumen
