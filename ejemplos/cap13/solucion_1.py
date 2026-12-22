from actuaria_tools import estimar_media, simular_cartera
from modelo import lam, pago

totales = simular_cartera(lam, pago, 10000, semilla=2026)
media, error = estimar_media(totales)

for recargo in (0, 0.10, 0.30):
    primas = media * (1 + recargo)
    casos = [int(S > primas) for S in totales]       # indicadoras
    p, error = estimar_media(casos)
    print(f"Recargo {recargo:4.0%}: probabilidad {p:.4f}, error {error:.4f}")
