import doctest
from actuaria_tools import riesgo

import gastos

def probar_modulo(modulo):
    resultado = doctest.testmod(modulo)
    if resultado.attempted == 0:
        raise ValueError(f"{modulo.__name__} no tiene doctests")
    return resultado.failed

print(probar_modulo(riesgo), "fallas en riesgo")
print(probar_modulo(gastos), "fallas en gastos")
