"""Clasificacion de perdidas y pago de siniestros (capitulo 2).

En este modulo, d es el deducible. No confundir con la tasa de
descuento, que lleva el mismo simbolo en el modulo tasas.
"""


def indicadora(X, d):
    """Indicadora del evento {X > d}: 1 si la perdida supera d, 0 si no.

    >>> indicadora(20000, 5000)
    1
    >>> indicadora(5000, 5000)
    0
    """
    if X > d:
        return 1
    else:
        return 0


def clasificar_riesgo(X, d, u):
    """Clasifica una perdida segun el tramo del contrato en que cae.

    X : monto de la perdida
    d : deducible
    u : perdida maxima cubierta

    >>> clasificar_riesgo(5000, 5000, 50000)
    'sin pago'
    >>> clasificar_riesgo(20000, 5000, 50000)
    'pago parcial'
    >>> clasificar_riesgo(50000, 5000, 50000)
    'pago maximo'
    >>> clasificar_riesgo(20000, 50000, 5000)
    Traceback (most recent call last):
        ...
    ValueError: u debe ser mayor que d
    """
    if X < 0 or d < 0:
        raise ValueError("X y d no pueden ser negativos")
    if u <= d:
        raise ValueError("u debe ser mayor que d")
    if X <= d:
        return "sin pago"
    elif X < u:
        return "pago parcial"
    else:
        return "pago maximo"


def pago_siniestro(X, d, u):
    """Pago por perdida con deducible d y perdida maxima cubierta u.

    >>> pago_siniestro(3000, 5000, 50000)
    0
    >>> pago_siniestro(20000, 5000, 50000)
    15000
    >>> pago_siniestro(80000, 5000, 50000)
    45000
    """
    tramo = clasificar_riesgo(X, d, u)
    if tramo == "sin pago":
        return 0
    elif tramo == "pago parcial":
        return X - d
    else:
        return u - d
