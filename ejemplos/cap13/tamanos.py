from statistics import fmean, stdev
from actuaria_tools import percentil, simular_cartera
from modelo import pago

print("polizas   E[S] por poliza   desv/media   p99/media")
for polizas in (5, 100, 1000, 10000):
    totales = simular_cartera(0.05 * polizas, pago, 2000, semilla=2026)
    media = fmean(totales)
    print(f"{polizas:7,} {media / polizas:17,.2f}"
          f" {stdev(totales) / media:12.2f} {percentil(totales, 0.99) / media:11.2f}")
