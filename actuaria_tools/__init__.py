"""actuaria_tools: biblioteca que se construye a lo largo del libro."""

__version__ = "0.1.0"

from .acumulacion import (
    capital_final,
    factor_acumulacion,
    interes_compuesto,
    periodos_objetivo,
    valor_futuro_pagos,
    valor_presente,
)
from .cartera import pago_poliza, portafolio_polizas, prima_total
from .flujos import biseccion, convexidad, duracion, tir, vpn
from .riesgo import clasificar_riesgo, indicadora, pago_siniestro
from .simulacion import (
    estimar_media,
    percentil,
    simular_cartera,
    simular_exponencial,
    simular_poisson,
)
from .tasas import (
    factor_descuento,
    fuerza_interes,
    tasa_descuento,
    tasa_efectiva,
    tasa_nominal,
)
