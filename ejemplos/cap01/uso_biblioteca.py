from actuaria_tools import (factor_descuento, fuerza_interes,
                            tasa_descuento, tasa_efectiva, tasa_nominal)

i = tasa_efectiva(0.36, 12)

print(f"i     = {i:.6f}")
print(f"i(12) = {tasa_nominal(i, 12):.6f}")
print(f"v     = {factor_descuento(i):.6f}")
print(f"d     = {tasa_descuento(i):.6f}")
print(f"delta = {fuerza_interes(i):.6f}")
