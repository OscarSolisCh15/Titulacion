import math


def valor_presente_pagos(R, i, n):
    """Valor presente de n pagos vencidos de monto R.

    >>> round(valor_presente_pagos(1000, 0.25, 2), 2)
    1440.0
    """
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    v = 1 / (1 + i)
    total = 0
    for t in range(1, n + 1):
        total = total + R * v ** t
    return total


i = 0.0075
n = 120
v = 1 / (1 + i)
ciclo = valor_presente_pagos(2000, i, n)
print(f"{ciclo:,.2f}")
print(math.isclose(ciclo, 2000 * (1 - v ** n) / i))
