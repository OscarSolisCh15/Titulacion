from actuaria_tools import tir

flujos = [-1000, 2300, -1320]
print(f"{tir(flujos, 0, 0.15):.4%}")
print(f"{tir(flujos, 0.15, 1):.4%}")
print(tir(flujos))
