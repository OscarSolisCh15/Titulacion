R = 1000
i = 0.01
n = 12

monto = 0                          # antes del ciclo
for t in range(1, n + 1):          # hasta n inclusive
    monto = monto * (1 + i) + R    # factor completo

print(f"{monto:,.2f}")
