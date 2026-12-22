# Cifras que el texto del capitulo 11 cita dentro de un parrafo
from math import ceil, log2
from actuaria_tools import tir

flujos = [-100000, 20000, 30000, 40000, 30000]
print(rf"\newcommand{{\capOnceTir}}{{{100 * tir(flujos):.2f}}}")
print(rf"\newcommand{{\capOnceSuma}}{{{sum(flujos):,}}}")
print(rf"\newcommand{{\capOnceVueltas}}{{{ceil(log2(1.5 / 1e-10))}}}")
