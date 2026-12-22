import random
from math import exp
from modelo import pago

def poisson(lam, azar):
    uniforme = azar.random()
    n = 0
    p = acumulada = exp(-lam)
    while uniforme > acumulada:
        n = n + 1
        p = p * lam / n
        acumulada = acumulada + p
    return n

def simular_cartera(lam, pago, n):
    azar = random.Random(2026)
    return [sum(pago(azar) for j in range(poisson(lam, azar)))
            for k in range(n)]

print([round(S) for S in simular_cartera(50, pago, 4)])
print([round(S) for S in simular_cartera(-50, pago, 4)])
