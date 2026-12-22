from math import exp
from actuaria_tools import estimar_media, percentil, simular_cartera
from modelo import d, lam, pago, theta, u

totales = simular_cartera(lam, pago, 10000, semilla=2026)
media, error = estimar_media(totales)
exacto = lam * theta * (exp(-d / theta) - exp(-u / theta))

print(f"E[S] estimada:   {media:12,.2f}")
print(f"Intervalo 95 %:  {media - 1.96 * error:12,.2f} a "
      f"{media + 1.96 * error:,.2f}")
print(f"E[S] exacta:     {exacto:12,.2f}")
print(f"Prima de riesgo: {media / 1000:12,.2f} por poliza")
for p in (0.50, 0.95, 0.99):
    print(f"Percentil {p:.0%}:   {percentil(totales, p):12,.2f}")
