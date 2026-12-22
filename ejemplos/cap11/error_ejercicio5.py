# Tasa anual de un credito de 10000 con doce pagos mensuales de 1000
def vpn(flujos, i):
    return sum(R / (1 + i) ** t for t, R in enumerate(flujos, start=1))

def tir(flujos):
    a, b = 0.001, 1
    while b - a > 1e-10:
        medio = (a + b) / 2
        if vpn(flujos, a) * vpn(flujos, medio) > 0:
            b = medio
        else:
            a = medio
    return a

print(f"{12 * tir([10000] + [-1000] * 12):.2%}")
