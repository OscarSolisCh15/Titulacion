from actuaria_tools import riesgo, tasas

print(f"{tasas.tasa_descuento(0.25):.2f}")          # d: tasa de descuento
print(riesgo.pago_siniestro(20000, 5000, 50000))    # d: deducible
