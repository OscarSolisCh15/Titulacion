C = 10000
i = 0.10
objetivo = 20000

monto = C
n = 0
while monto < objetivo:
    monto = monto * (1 + i)
    n = n + 1

print("Periodos:", n)
print(f"Monto alcanzado: {monto:,.2f}")
