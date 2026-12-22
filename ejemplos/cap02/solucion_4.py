def clasificar_tasa(i):
    """Clasifica una tasa en decimal.

    >>> clasificar_tasa(0.05)
    'Tasa media'
    >>> clasificar_tasa(0.10)
    'Tasa alta'
    """
    if i < 0:
        raise ValueError("la tasa no puede ser negativa")
    elif i < 0.05:
        return "Tasa baja"
    elif i < 0.10:
        return "Tasa media"
    else:
        return "Tasa alta"

print(clasificar_tasa(0.05))
print(clasificar_tasa(5))
