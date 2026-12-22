from actuaria_tools import biseccion, interes_compuesto

def tasa_objetivo(C, objetivo, n):
    """Tasa por periodo con la que C llega al objetivo en n periodos.

    >>> round(tasa_objetivo(1000, 1210, 2), 6)
    0.1
    """
    return biseccion(lambda i: interes_compuesto(C, i, n) - objetivo, 0, 1)

print(f"{tasa_objetivo(10000, 20000, 8):.4%}")
print(f"{(20000 / 10000) ** (1 / 8) - 1:.4%}")
