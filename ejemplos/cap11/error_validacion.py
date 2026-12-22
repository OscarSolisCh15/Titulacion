from actuaria_tools import vpn

def biseccion(f, a, b):
    if f(a) * f(b) > 0:
        raise ValueError("f no cambia de signo entre a y b")
    while b - a > 1e-10:
        medio = (a + b) / 2
        if f(a) * f(medio) <= 0:
            b = medio
        else:
            a = medio
    return (a + b) / 2

flujos = [-100000, 20000, 30000, 40000, 30000]

def valor(i):
    return vpn(flujos, i)

print(f"{biseccion(valor, 0, 1):.4%}")
print(f"{biseccion(valor, 0.20, 1):.4%}")
