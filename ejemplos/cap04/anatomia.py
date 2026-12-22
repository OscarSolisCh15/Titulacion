def interes_compuesto(C, i, n):
    monto = C * (1 + i) ** n
    return monto

deuda = interes_compuesto(100000, 0.11, 1.5)
print(f"{deuda:,.2f}")
