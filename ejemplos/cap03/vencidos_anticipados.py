R = 2000
i = 0.0075
n = 120

vencidos = 0
anticipados = 0
for t in range(1, n + 1):
    vencidos = vencidos * (1 + i) + R
    anticipados = (anticipados + R) * (1 + i)

print(f"Vencidos:    {vencidos:,.2f}")
print(f"Anticipados: {anticipados:,.2f}")
