import random
from actuaria_tools import estimar_media

def esperanza_empirica(n, semilla):
    azar = random.Random(semilla)
    return estimar_media([1000 + 4000 * azar.random() for k in range(n)])

for n in (100, 10000):
    media, error = esperanza_empirica(n, 2026)
    print(f"n = {n:6,}: {media:,.2f}, error estandar {error:.2f}")
