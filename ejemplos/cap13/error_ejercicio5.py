# Percentil 99 del pago anual de la cartera, con 5000 simulaciones
import random
from actuaria_tools import simular_poisson
from modelo import lam, pago

totales = []
for k in range(5000):
    azar = random.Random(7)
    totales.append(simular_poisson(lam, azar) * pago(azar))

print(f"{totales[int(0.99 * 5000)]:,.2f}")
