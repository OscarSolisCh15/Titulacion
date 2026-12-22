from actuaria_tools import tir, vpn

A = [-1000, 1500]
B = [-10000, 12000]
for nombre, flujos in (("A", A), ("B", B)):
    print(f"{nombre}: TIR {tir(flujos):.1%}, "
          f"VPN al 10 % {vpn(flujos, 0.10):,.2f}")
