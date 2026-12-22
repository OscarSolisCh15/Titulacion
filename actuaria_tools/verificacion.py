"""Comprobacion de la biblioteca con sus propios doctests (capitulo 7)."""

import doctest

from actuaria_tools import acumulacion, cartera, flujos, riesgo, simulacion, tasas

MODULOS = (tasas, riesgo, acumulacion, cartera, flujos, simulacion)


def probar_modulo(modulo):
    """Ejecuta los doctests de un modulo y devuelve cuantos hizo.

    >>> probar_modulo(tasas) > 0
    True
    >>> import keyword
    >>> probar_modulo(keyword)
    Traceback (most recent call last):
        ...
    ValueError: keyword no tiene doctests
    """
    resultado = doctest.testmod(modulo)
    if resultado.attempted == 0:
        raise ValueError(f"{modulo.__name__} no tiene doctests")
    if resultado.failed > 0:
        raise ValueError(f"{modulo.__name__} no paso sus doctests")
    return resultado.attempted


def verificar():
    """Prueba todos los modulos: nombre de cada uno y ejemplos ejecutados.

    >>> "actuaria_tools.tasas" in verificar()
    True
    """
    return {modulo.__name__: probar_modulo(modulo) for modulo in MODULOS}
