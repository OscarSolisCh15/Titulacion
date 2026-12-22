# Cifras que el texto del capitulo 5 cita dentro de un parrafo
from actuaria_tools import pago_poliza, portafolio_polizas
from cartera_ejemplo import polizas, siniestros

portafolio = portafolio_polizas(polizas)
S = sum(pago_poliza(portafolio, clave, X) for clave, X in siniestros)
perdidas = sum(X for clave, X in siniestros)
print(rf"\newcommand{{\capCincoPago}}{{{S:,}}}")
print(rf"\newcommand{{\capCincoPerdidas}}{{{perdidas:,}}}")
