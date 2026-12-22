# Cifras que el texto del capitulo 4 cita dentro de un parrafo
from actuaria_tools import interes_compuesto

montos = (interes_compuesto(100000, 0.11, 1.5),
          interes_compuesto(100000, 0.11 / 12, 18),
          interes_compuesto(100000, 0.0087, 18))
print(rf"\newcommand{{\capCuatroRango}}{{{max(montos) - min(montos):,.0f}}}")
