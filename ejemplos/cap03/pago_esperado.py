from actuaria_tools import pago_siniestro

d = 5000
u = 50000

pago_esperado = 0
for x, p in ((0, 0.80), (3000, 0.10), (20000, 0.07), (80000, 0.03)):
    pago_esperado = pago_esperado + pago_siniestro(x, d, u) * p

print(f"Pago esperado: {pago_esperado:,.2f}")
