from actuaria_tools import simular_cartera
from modelo import lam, pago

totales = simular_cartera(lam, pago, 10000, semilla=2026)
ancho = 100000
conteo = {}
for S in totales:
    clase = int(S // ancho)
    conteo[clase] = conteo.get(clase, 0) + 1

for clase in range(min(conteo), max(conteo) + 1):
    veces = conteo.get(clase, 0)
    print(f"{clase * ancho:9,} {veces:5} " + "*" * round(veces / 60))
