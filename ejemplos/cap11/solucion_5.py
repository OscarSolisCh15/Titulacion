from actuaria_tools import tasa_efectiva

def vpn(flujos, i):
    return sum(R / (1 + i) ** t for t, R in enumerate(flujos))

def tir(flujos):
    a, b = 0.001, 1
    while b - a > 1e-10:
        medio = (a + b) / 2
        if vpn(flujos, a) * vpn(flujos, medio) > 0:
            a = medio
        else:
            b = medio
    return a

i = tir([10000] + [-1000] * 12)
print(f"{tasa_efectiva(12 * i, 12):.2%}")
