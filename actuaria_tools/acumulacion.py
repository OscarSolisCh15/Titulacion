"""Acumulacion de capital y de pagos periodicos (capitulos 3 y 4).

La tasa i y el plazo n deben referirse al mismo periodo: si los pagos
son mensuales, i es la tasa efectiva mensual y n el numero de meses.
"""


def capital_final(C, i, n):
    """Monto de un capital C tras n periodos a la tasa efectiva i.

    >>> round(capital_final(1000, 0.10, 2), 2)
    1210.0
    >>> capital_final(1000, 0.10, 0)
    1000
    >>> capital_final(1000, 0.10, -1)
    Traceback (most recent call last):
        ...
    ValueError: n no puede ser negativo
    """
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    if n < 0:
        raise ValueError("n no puede ser negativo")
    monto = C
    for t in range(1, n + 1):
        monto = monto * (1 + i)
    return monto


def valor_futuro_pagos(R, i, n):
    """Valor futuro de n pagos vencidos de monto R a la tasa efectiva i.

    >>> round(valor_futuro_pagos(1000, 0.10, 3), 2)
    3310.0
    >>> valor_futuro_pagos(1000, 0, 3)
    3000
    """
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    if n < 0:
        raise ValueError("n no puede ser negativo")
    monto = 0
    for t in range(1, n + 1):
        monto = monto * (1 + i) + R
    return monto


def periodos_objetivo(C, i, objetivo):
    """Periodos necesarios para que C alcance o supere el objetivo.

    >>> periodos_objetivo(1000, 0.10, 2000)
    8
    >>> periodos_objetivo(1000, 0.10, 1000)
    0
    >>> periodos_objetivo(1000, 0, 2000)
    Traceback (most recent call last):
        ...
    ValueError: C e i deben ser positivos
    """
    if C <= 0 or i <= 0:
        raise ValueError("C e i deben ser positivos")
    monto = C
    n = 0
    while monto < objetivo:
        monto = monto * (1 + i)
        n = n + 1
    return n


def factor_acumulacion(i, n):
    """Factor (1 + i)^n. El plazo n puede ser fraccionario.

    >>> factor_acumulacion(0.25, 2)
    1.5625
    >>> factor_acumulacion(0.25, 0)
    1.0
    >>> factor_acumulacion(-1.5, 0.5)
    Traceback (most recent call last):
        ...
    ValueError: i debe ser mayor que -1
    """
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    if n < 0:
        raise ValueError("n no puede ser negativo")
    return (1 + i) ** n


def interes_compuesto(C, i, n):
    """Monto de C a interes compuesto: C (1 + i)^n.

    Devuelve capital mas intereses, no solo los intereses.

    >>> interes_compuesto(1000, 0.25, 2)
    1562.5
    >>> round(interes_compuesto(1000, 0.21, 0.5), 2)
    1100.0
    """
    return C * factor_acumulacion(i, n)


def valor_presente(monto, i, n):
    """Valor hoy de un monto que se paga dentro de n periodos.

    >>> valor_presente(1562.5, 0.25, 2)
    1000.0
    """
    return monto / factor_acumulacion(i, n)
