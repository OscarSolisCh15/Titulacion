# Valor futuro de 12 pagos mensuales vencidos de 1000 pesos,
# con tasa efectiva mensual del 1 %
R = 1000
i = 0.01
n = 12

for t in range(1, n):
    monto = 0
    monto = monto * i + R

print(f"{monto:,.2f}")
