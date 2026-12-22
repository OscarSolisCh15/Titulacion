from actuaria_tools import cartera, tasas

polizas = [
    {"clave": "B-1", "x": 30, "d": 2000, "u": 40000, "P": 9000, "vigente": True},
    {"clave": "B-2", "x": 58, "d": 5000, "u": 60000, "P": 8000, "vigente": True},
]
portafolio = cartera.portafolio_polizas(polizas)

pago = cartera.pago_poliza(portafolio, "B-1", 12000)
primas = cartera.prima_total(portafolio)
v = tasas.factor_descuento(0.11)

print(f"Siniestralidad: {pago / primas:.2%}")
print(f"Con el pago descontado un anio: {pago * v / primas:.2%}")
