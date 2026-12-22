import math
from actuaria_tools import capital_final, valor_futuro_pagos

i = 0.0075
n = 120

ciclo = capital_final(10000, i, n)
formula = 10000 * (1 + i) ** n
print(ciclo == formula)
print(math.isclose(ciclo, formula))

ciclo = valor_futuro_pagos(2000, i, n)
formula = 2000 * ((1 + i) ** n - 1) / i
print(math.isclose(ciclo, formula))
