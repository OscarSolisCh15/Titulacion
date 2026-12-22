from actuaria_tools import tir, vpn

flujos = [-100000, 20000, 30000, 40000, 30000]
i = tir(flujos)
print(f"TIR: {i:.4%}")
print(f"VPN a esa tasa: {abs(vpn(flujos, i)):.4f}")
