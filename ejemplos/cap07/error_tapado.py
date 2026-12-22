from actuaria_tools import tasas

for tasas in (0.24, 0.36):
    print(tasas.tasa_efectiva(tasas, 12))
