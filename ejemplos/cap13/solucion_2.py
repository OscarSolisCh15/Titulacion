from statistics import fmean
from actuaria_tools import pago_siniestro, simular_cartera, simular_exponencial

for d in (0, 5000, 10000):
    def pago(azar):
        return pago_siniestro(simular_exponencial(20000, azar), d, 50000)

    totales = simular_cartera(50, pago, 5000, semilla=2026)
    print(f"d = {d:6,}: prima de riesgo {fmean(totales) / 1000:8,.2f}")
