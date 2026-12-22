C = 10000
i = 0.10
n = 3

monto = C
for t in range(1, n + 1):
    monto = monto * (1 + i)
    print(f"Periodo {t}: {monto:,.2f}")

print(f"Monto final: {monto:,.2f}")
