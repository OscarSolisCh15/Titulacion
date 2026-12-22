def resumen(montos):
    """Estadisticas basicas de una lista de siniestros.

    >>> resumen([10, 20, 60])["promedio"]
    30.0
    """
    if len(montos) == 0:
        raise ValueError("no hay siniestros")
    return {"n": len(montos), "total": sum(montos),
            "promedio": sum(montos) / len(montos), "maximo": max(montos)}

for nombre, valor in resumen([45000, 20000, 135000, 9000]).items():
    print(nombre, valor)
