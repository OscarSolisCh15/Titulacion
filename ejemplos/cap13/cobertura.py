from math import exp
from actuaria_tools import estimar_media, simular_cartera
from modelo import d, lam, pago, theta, u

exacto = lam * theta * (exp(-d / theta) - exp(-u / theta))
aciertos = 0
for semilla in range(1, 201):
    media, error = estimar_media(simular_cartera(lam, pago, 200, semilla))
    if abs(media - exacto) <= 1.96 * error:
        aciertos = aciertos + 1

print(aciertos, "de 200 intervalos contienen el valor exacto")
