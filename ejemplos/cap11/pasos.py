from actuaria_tools import vpn

flujos = [-100000, 20000, 30000, 40000, 30000]
a, b = 0.04, 0.08
for paso in range(1, 7):
    medio = (a + b) / 2
    valor = vpn(flujos, medio)
    print(f"{paso}: [{a:.6f}, {b:.6f}]  VPN({medio:.6f}) = {valor:9,.2f}")
    if valor > 0:
        a = medio
    else:
        b = medio
