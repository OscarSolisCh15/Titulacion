import math
from actuaria_tools import factor_descuento, fuerza_interes, tasa_descuento

i = 0.11
v = factor_descuento(i)
d = tasa_descuento(i)
delta = fuerza_interes(i)

print(f"v = {v:.6f}, d = {d:.6f}, delta = {delta:.6f}")
print(math.isclose(d, 1 - v))
print(math.isclose(d, i * v))
print(math.isclose(math.exp(delta), 1 + i))
