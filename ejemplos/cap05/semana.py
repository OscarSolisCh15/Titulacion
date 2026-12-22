from actuaria_tools import pago_poliza, portafolio_polizas, prima_total
from cartera_ejemplo import polizas, siniestros

portafolio = portafolio_polizas(polizas)

S = 0
for clave, X in siniestros:
    pago = pago_poliza(portafolio, clave, X)
    S = S + pago
    print(f"{clave}  perdida {X:8,}  pago {pago:7,}")

print(f"Pago total:  {S:,}")
print(f"Prima total: {prima_total(portafolio):,}")
