from actuaria_tools import tir, vpn

flujos = [-100000, 20000, 30000, 40000, 30000]

def derivada(i):
    return -vpn([t * R for t, R in enumerate(flujos)], i) / (1 + i)

i = 0.10
for paso in range(1, 5):
    i = i - vpn(flujos, i) / derivada(i)
    print(f"{paso}: {i:.10f}")

print(f"Biseccion: {tir(flujos):.10f}")
