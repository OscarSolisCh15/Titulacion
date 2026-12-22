C = 50000
for i in (0.06, 0.09, 0.12):
    monto = C
    n = 0
    while monto < 2 * C:
        monto = monto * (1 + i)
        n = n + 1
    print(f"i = {i:.0%}: {n} periodos, regla del 72: {72 / (100 * i):.1f}")
