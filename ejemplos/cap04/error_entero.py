def interes_compuesto(C, i, n):
    n = int(n)                      # imita a "int periodos"
    return C * (1 + i) ** n

print(f"{interes_compuesto(100000, 0.11, 1.5):,.2f}")    # incorrecto
print(f"{100000 * (1 + 0.11) ** 1.5:,.2f}")              # correcto
