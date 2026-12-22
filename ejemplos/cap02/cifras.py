# Cifras que el texto del capitulo 2 cita dentro de un parrafo
from actuaria_tools import pago_siniestro

d, u = 5000, 50000
print(rf"\newcommand{{\capDosPagoA}}{{{pago_siniestro(3000, d, u):,}}}")
print(rf"\newcommand{{\capDosPagoB}}{{{pago_siniestro(20000, d, u):,}}}")
print(rf"\newcommand{{\capDosPagoC}}{{{pago_siniestro(80000, d, u):,}}}")
