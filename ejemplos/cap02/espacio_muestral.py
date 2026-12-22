from actuaria_tools import indicadora, pago_siniestro

d = 5000
u = 50000

# Cada termino es: valor en ese resultado * su probabilidad
prob_pago = (indicadora(0, d) * 0.80 + indicadora(3000, d) * 0.10
             + indicadora(20000, d) * 0.07 + indicadora(80000, d) * 0.03)

pago_esperado = (pago_siniestro(0, d, u) * 0.80
                 + pago_siniestro(3000, d, u) * 0.10
                 + pago_siniestro(20000, d, u) * 0.07
                 + pago_siniestro(80000, d, u) * 0.03)

print(f"Probabilidad de pago: {prob_pago:.2f}")
print(f"Pago esperado: {pago_esperado:,.2f}")
