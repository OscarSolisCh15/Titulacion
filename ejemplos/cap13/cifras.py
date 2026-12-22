# Cifras que el texto del capitulo 13 cita dentro de un parrafo
from actuaria_tools import estimar_media, percentil, simular_cartera
from modelo import lam, pago

totales = simular_cartera(lam, pago, 10000, semilla=2026)
media, error = estimar_media(totales)
print(rf"\newcommand{{\capTreceMedia}}{{{round(media, -3):,.0f}}}")
print(rf"\newcommand{{\capTreceAlto}}{{{round(percentil(totales, 0.99), -3):,.0f}}}")
