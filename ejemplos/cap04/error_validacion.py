def interes_compuesto(C, i, n):
    if i <= -1:
        raise ValueError("i debe ser mayor que -1")
    if n < 0:
        raise ValueError("n no puede ser negativo")
    return C * (1 + i) ** n

print(f"{interes_compuesto(1000, 0.10, 0.5):,.2f}")
print(f"{interes_compuesto(1000, -1.5, 0.5):,.2f}")
