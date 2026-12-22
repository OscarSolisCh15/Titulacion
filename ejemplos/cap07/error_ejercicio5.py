# Monto a un anio de una prima de 5000 mas gastos de 300, al 10 %
e = 300
from math import *
from actuaria_tools import tasas

tasas = 0.10
print(f"{(5000 + e) * (1 + tasas):,.2f}")
