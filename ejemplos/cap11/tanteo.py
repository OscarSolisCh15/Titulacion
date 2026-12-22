from actuaria_tools import vpn

flujos = [-100000, 20000, 30000, 40000, 30000]
for i in (0, 0.04, 0.08, 0.12, 0.16):
    print(f"{i:4.0%}: {vpn(flujos, i):10,.2f}")
