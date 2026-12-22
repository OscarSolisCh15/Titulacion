R = 2000
i = 0.0075
n = 120

for t in range(1, n + 1):
    monto = 0                      # borra lo acumulado
    monto = monto * (1 + i) + R

print(f"{monto:,.2f}")
