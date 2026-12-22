C = 10000
i = 0.10
n = 3

monto = C
for t in range(1, n):          # deberia terminar en n + 1
    monto = monto * (1 + i)
print(f"{monto:,.2f}")         # incorrecto

print(f"{C * (1 + i) ** n:,.2f}")    # correcto
