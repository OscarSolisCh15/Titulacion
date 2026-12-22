from actuaria_tools import clasificar_riesgo

conteo = {}
for X in [3000, 20000, 80000, 4500, 12000, 1000]:
    tramo = clasificar_riesgo(X, 5000, 50000)
    conteo[tramo] = conteo.get(tramo, 0) + 1

for tramo, veces in conteo.items():
    print(tramo, veces)
