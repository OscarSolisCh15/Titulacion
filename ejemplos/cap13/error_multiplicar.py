import random
from statistics import fmean, stdev
from actuaria_tools import simular_cartera, simular_poisson
from modelo import lam, pago

azar = random.Random(2026)
mal = [simular_poisson(lam, azar) * pago(azar) for k in range(10000)]
bien = simular_cartera(lam, pago, 10000, semilla=2026)

print(f"N * Y:   media {fmean(mal):10,.0f}  desviacion {stdev(mal):8,.0f}")
print(f"Suma:    media {fmean(bien):10,.0f}  desviacion {stdev(bien):8,.0f}")
