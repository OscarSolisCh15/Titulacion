def interes_compuesto(C, i, n):
    print(C * (1 + i) ** n)

total = interes_compuesto(1000, 0.25, 2) + interes_compuesto(1000, 0.25, 1)
