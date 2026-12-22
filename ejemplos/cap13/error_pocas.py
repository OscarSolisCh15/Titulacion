from actuaria_tools import percentil, simular_cartera
from modelo import lam, pago

for n in (50, 10000):
    estimaciones = [percentil(simular_cartera(lam, pago, n, semilla), 0.99)
                    for semilla in (1, 2, 3)]
    print(f"n = {n:6,}:", [f"{x:,.0f}" for x in estimaciones])
