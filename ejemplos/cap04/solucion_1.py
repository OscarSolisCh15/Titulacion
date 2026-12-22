import math
from actuaria_tools import tasa_descuento, valor_presente

def valor_presente_d(monto, d, n):
    """Valor presente con tasa de descuento efectiva d.

    >>> valor_presente_d(1000, 0.5, 2)
    250.0
    """
    if d >= 1:
        raise ValueError("d debe ser menor que 1")
    if n < 0:
        raise ValueError("n no puede ser negativo")
    return monto * (1 - d) ** n

con_i = valor_presente(20000, 0.09, 4)
con_d = valor_presente_d(20000, tasa_descuento(0.09), 4)
print(f"{con_i:,.2f}")
print(math.isclose(con_i, con_d))
