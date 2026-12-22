def capital_final(C, i, n):
    if n < 0:
        raise ValueError("n no puede ser negativo")
    monto = C
    for t in range(1, n + 1):
        monto = monto * (1 + i)
    return monto

print(f"{capital_final(10000, 0.10, 3):,.2f}")
print(f"{capital_final(10000, 0.10, -3):,.2f}")
