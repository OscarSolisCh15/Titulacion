"""Simulacion Monte Carlo de carteras de seguros (capitulo 13).

El argumento azar es un generador creado con random.Random(semilla).
El parametro de la Poisson se llama lam porque lambda es una palabra
reservada de Python.
"""

import math
import random
import statistics


def simular_poisson(lam, azar):
    """Un valor Poisson(lam) por el metodo de la transformada inversa.

    >>> azar = random.Random(1)
    >>> valores = [simular_poisson(2, azar) for k in range(20000)]
    >>> abs(statistics.fmean(valores) - 2) < 0.05
    True
    >>> simular_poisson(-1, azar)
    Traceback (most recent call last):
        ...
    ValueError: lam debe estar entre 0 y 700
    """
    if lam < 0 or lam > 700:            # exp(-lam) se vuelve 0 cerca de 745
        raise ValueError("lam debe estar entre 0 y 700")
    uniforme = azar.random()
    n = 0
    p = math.exp(-lam)                  # Pr(N = 0)
    acumulada = p
    while uniforme > acumulada and p > 0:
        n = n + 1
        p = p * lam / n                 # Pr(N = n) a partir de Pr(N = n - 1)
        acumulada = acumulada + p
    return n


def simular_exponencial(theta, azar):
    """Un valor exponencial con media theta.

    >>> azar = random.Random(1)
    >>> valores = [simular_exponencial(10, azar) for k in range(20000)]
    >>> abs(statistics.fmean(valores) - 10) < 0.3
    True
    """
    if theta <= 0:
        raise ValueError("theta debe ser positiva")
    return -theta * math.log(1 - azar.random())


def simular_cartera(lam, pago, n, semilla):
    """Simula n periodos y devuelve el pago total S de cada uno.

    lam     : numero esperado de siniestros por periodo
    pago    : funcion que recibe azar y devuelve el pago de un siniestro
    n       : numero de simulaciones
    semilla : fija la secuencia para poder repetir el resultado

    >>> simular_cartera(0, lambda azar: 100, 3, 1)
    [0, 0, 0]
    >>> a = simular_cartera(5, lambda azar: 100, 50, 1)
    >>> a == simular_cartera(5, lambda azar: 100, 50, 1)
    True
    """
    if n < 1:
        raise ValueError("n debe ser al menos 1")
    azar = random.Random(semilla)
    totales = []
    for k in range(n):
        N = simular_poisson(lam, azar)
        totales.append(sum(pago(azar) for j in range(N)))
    return totales


def estimar_media(valores):
    """Media muestral y su error estandar.

    >>> estimar_media([1, 1, 1, 1])
    (1.0, 0.0)
    """
    if len(valores) < 2:
        raise ValueError("se necesitan al menos dos valores")
    error = statistics.stdev(valores) / math.sqrt(len(valores))
    return statistics.fmean(valores), error


def percentil(valores, p):
    """Menor valor observado que acumula al menos una proporcion p.

    >>> percentil([40, 10, 30, 20], 0.50)
    20
    >>> percentil([40, 10, 30, 20], 1)
    40
    """
    if len(valores) == 0 or p <= 0 or p > 1:
        raise ValueError("se requieren datos y 0 < p <= 1")
    posicion = math.ceil(round(p * len(valores), 9))
    return sorted(valores)[posicion - 1]
