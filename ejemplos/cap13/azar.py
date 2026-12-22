import random

azar = random.Random(2026)
print([round(azar.random(), 4) for k in range(3)])
print([round(azar.random(), 4) for k in range(3)])

azar = random.Random(2026)          # misma semilla, misma secuencia
print([round(azar.random(), 4) for k in range(3)])
