# Cifras que el texto del capitulo 1 cita dentro de un parrafo
from actuaria_tools import tasa_efectiva, tasa_nominal

i = tasa_efectiva(0.36, 12)
print(rf"\newcommand{{\capUnoEfectiva}}{{{100 * i:.2f}}}")
print(rf"\newcommand{{\capUnoInteresA}}{{{10000 * i:,.2f}}}")
print(rf"\newcommand{{\capUnoInteresB}}{{{10000 * 0.40:,.2f}}}")
print(rf"\newcommand{{\capUnoNominalB}}{{{100 * tasa_nominal(0.40, 12):.2f}}}")
