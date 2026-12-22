import random
from modelo import pago

pagos = []
for k in range(4):
    azar = random.Random(2026)      # reinicia la secuencia
    pagos.append(round(pago(azar), 2))
print(pagos)

azar = random.Random(2026)          # una sola vez
print([round(pago(azar), 2) for k in range(4)])
