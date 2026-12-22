import random
from actuaria_tools import percentil, simular_poisson
from modelo import lam, pago

azar = random.Random(7)                              # antes del ciclo
totales = []
for k in range(5000):
    N = simular_poisson(lam, azar)
    totales.append(sum(pago(azar) for j in range(N)))  # N pagos distintos

print(f"{percentil(totales, 0.99):,.2f}")            # datos ordenados
