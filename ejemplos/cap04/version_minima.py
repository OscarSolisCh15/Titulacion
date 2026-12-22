def interes_compuesto(C, i, n):
    return C * (1 + i) ** n

print(f"{interes_compuesto(1000, 0.10, 0.5):,.2f}")
print(f"{interes_compuesto(1000, -1.5, 0.5):,.2f}")
