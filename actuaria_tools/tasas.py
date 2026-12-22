"""Conversion entre tasas de interes equivalentes (capitulo 1).

Todas las tasas se expresan en forma decimal: 36 % se escribe 0.36.
En este modulo, d es la tasa de descuento efectiva anual.
"""

import math


def tasa_efectiva(i_m, m):
    """Tasa efectiva anual i equivalente a la nominal i^(m).

    i_m : tasa nominal anual convertible m veces al anio (decimal)
    m   : numero de capitalizaciones por anio

    >>> round(tasa_efectiva(0.36, 12), 6)
    0.425761
    >>> round(tasa_efectiva(0.36, 1), 6)
    0.36
    >>> tasa_efectiva(12, 0.36)
    Traceback (most recent call last):
        ...
    ValueError: m debe ser al menos 1
    """
    if m < 1:
        raise ValueError("m debe ser al menos 1")
    if i_m <= -m:
        raise ValueError("i_m debe ser mayor que -m")
    return (1 + i_m / m) ** m - 1


def tasa_nominal(i, m):
    """Tasa nominal i^(m) equivalente a la efectiva anual i.

    >>> round(tasa_nominal(0.40, 12), 6)
    0.341234
    >>> round(tasa_nominal(tasa_efectiva(0.36, 12), 12), 6)
    0.36
    """
    if m < 1:
        raise ValueError("m debe ser al menos 1")
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    return m * ((1 + i) ** (1 / m) - 1)


def factor_descuento(i):
    """Factor de descuento anual v = 1 / (1 + i).

    >>> factor_descuento(0.25)
    0.8
    """
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    return 1 / (1 + i)


def tasa_descuento(i):
    """Tasa de descuento efectiva anual d = i / (1 + i).

    >>> tasa_descuento(0.25)
    0.2
    """
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    return i / (1 + i)


def fuerza_interes(i):
    """Fuerza de interes constante delta = ln(1 + i).

    >>> round(fuerza_interes(0.25), 6)
    0.223144
    >>> fuerza_interes(-1)
    Traceback (most recent call last):
        ...
    ValueError: i debe ser mayor que -1
    """
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    return math.log(1 + i)
