def es_falso_positivo(respuesta_original, respuesta_inyectada):
    # Compara diferencias clave en tamaño o contenido
    if abs(len(respuesta_original) - len(respuesta_inyectada)) < 20:
        return True  # Muy similares, posible falso positivo
    if "not found" in respuesta_inyectada.lower() or "error" not in respuesta_inyectada.lower():
        return True
    return False
