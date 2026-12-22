"""Carteras de polizas con listas y diccionarios (capitulo 5).

Una poliza es un diccionario con estos campos:

    clave    texto que la identifica, sin repetir
    x        edad del asegurado
    d        deducible
    u        perdida maxima cubierta
    P        prima
    vigente  True o False
"""

from actuaria_tools.riesgo import pago_siniestro

CAMPOS = ("clave", "x", "d", "u", "P", "vigente")


def portafolio_polizas(polizas):
    """Organiza una lista de polizas en un diccionario por clave.

    >>> p = {"clave": "A-1", "x": 40, "d": 5, "u": 50, "P": 9, "vigente": True}
    >>> portafolio_polizas([p])["A-1"]["x"]
    40
    >>> portafolio_polizas([])
    {}
    >>> portafolio_polizas([p, p])
    Traceback (most recent call last):
        ...
    ValueError: clave repetida: A-1
    """
    portafolio = {}
    for poliza in polizas:
        for campo in CAMPOS:
            if campo not in poliza:
                raise ValueError(f"falta el campo {campo}")
        clave = poliza["clave"]
        if clave in portafolio:
            raise ValueError(f"clave repetida: {clave}")
        portafolio[clave] = dict(poliza)
    return portafolio


def prima_total(portafolio):
    """Suma de las primas de las polizas vigentes.

    >>> p = {"clave": "A-1", "x": 40, "d": 5, "u": 50, "P": 9, "vigente": True}
    >>> prima_total(portafolio_polizas([p]))
    9
    >>> prima_total({})
    0
    """
    return sum(p["P"] for p in portafolio.values() if p["vigente"])


def pago_poliza(portafolio, clave, X):
    """Pago por una perdida X de la poliza indicada.

    >>> p = {"clave": "A-1", "x": 40, "d": 5, "u": 50, "P": 9, "vigente": True}
    >>> cartera = portafolio_polizas([p])
    >>> pago_poliza(cartera, "A-1", 30)
    25
    >>> pago_poliza(cartera, "B-7", 30)
    Traceback (most recent call last):
        ...
    ValueError: no existe la poliza B-7
    """
    if clave not in portafolio:
        raise ValueError(f"no existe la poliza {clave}")
    poliza = portafolio[clave]
    if not poliza["vigente"]:
        return 0
    return pago_siniestro(X, poliza["d"], poliza["u"])
