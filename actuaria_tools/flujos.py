"""Valor presente neto, tasa interna de retorno y duracion (capitulo 11).

Un flujo es una lista [R_0, R_1, ..., R_n]: la posicion es el periodo en
que ocurre cada pago. Los ingresos son positivos y los egresos, negativos.
"""


def vpn(flujos, i):
    """Valor presente neto de los flujos a la tasa i por periodo.

    >>> vpn([-100, 125], 0.25)
    0.0
    >>> vpn([50], 0.25)
    50.0
    """
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    return sum(R / (1 + i) ** t for t, R in enumerate(flujos))


def biseccion(f, a, b, tol=1e-10):
    """Raiz de una funcion continua f que cambia de signo en [a, b].

    >>> round(biseccion(lambda x: x ** 2 - 2, 0, 2), 6)
    1.414214
    >>> biseccion(lambda x: x ** 2 + 1, 0, 2)
    Traceback (most recent call last):
        ...
    ValueError: f no cambia de signo entre a y b
    """
    if a >= b or tol <= 0:
        raise ValueError("se requiere a < b y tol > 0")
    if f(a) * f(b) > 0:
        raise ValueError("f no cambia de signo entre a y b")
    while b - a > tol:
        medio = (a + b) / 2
        if medio == a or medio == b:    # no hay float intermedio
            break
        if f(a) * f(medio) <= 0:
            b = medio
        else:
            a = medio
    return (a + b) / 2


def tir(flujos, a=-0.5, b=1.0):
    """Tasa interna de retorno por periodo, buscada entre a y b.

    Si los flujos cambian de signo mas de una vez puede haber varias;
    en ese caso conviene elegir el intervalo.

    >>> round(tir([-100, 125]), 6)
    0.25
    >>> tir([100, 125])
    Traceback (most recent call last):
        ...
    ValueError: f no cambia de signo entre a y b
    """
    return biseccion(lambda i: vpn(flujos, i), a, b)


def duracion(flujos, i):
    """Duracion de Macaulay: tiempo promedio ponderado por valor presente.

    >>> round(duracion([0, 0, 0, 1000], 0.08), 6)
    3.0
    """
    total = vpn(flujos, i)
    if total == 0:
        raise ValueError("el valor presente es cero")
    return vpn([t * R for t, R in enumerate(flujos)], i) / total


def convexidad(flujos, i):
    """Segunda derivada del valor presente respecto a i, entre el valor.

    >>> round(convexidad([0, 1000], 0.25), 6)
    1.28
    """
    total = vpn(flujos, i)
    if total == 0:
        raise ValueError("el valor presente es cero")
    segunda = vpn([t * (t + 1) * R for t, R in enumerate(flujos)], i)
    return segunda / (1 + i) ** 2 / total
