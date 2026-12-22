# Cifras que el texto del capitulo 3 cita dentro de un parrafo
from actuaria_tools import valor_futuro_pagos

total = valor_futuro_pagos(2000, 0.09 / 12, 120)
print(rf"\newcommand{{\capTresTotal}}{{{total:,.0f}}}")
print(rf"\newcommand{{\capTresDepositos}}{{{2000 * 120:,}}}")
print(rf"\newcommand{{\capTresIntereses}}{{{total - 2000 * 120:,.0f}}}")
