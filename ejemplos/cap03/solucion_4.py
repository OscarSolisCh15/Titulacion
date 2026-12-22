def promedio(montos):
    suma = 0
    n = 0
    for x in montos:
        suma = suma + x
        n = n + 1
    if n == 0:
        raise ValueError("no hay siniestros que promediar")
    return suma / n

print(promedio((3000, 20000, 80000, 5000)))
