siniestros = [3000, 20000, 80000]
n = len(siniestros)

suma = 0
for k in range(1, n + 1):
    suma = suma + siniestros[k]
    print(k, suma)
