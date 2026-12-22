import random
from math import exp
from actuaria_tools import estimar_media
from modelo import d, pago, theta, u

exacto = theta * (exp(-d / theta) - exp(-u / theta))
print(f"Valor exacto: {exacto:,.2f}")

azar = random.Random(2026)
for n in (100, 10000, 400000):
    media, error = estimar_media([pago(azar) for k in range(n)])
    print(f"n = {n:7,}: {media:10,.2f}  error estandar {error:8,.2f}")
