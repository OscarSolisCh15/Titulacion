import math
from actuaria_tools import (capital_final, interes_compuesto,
                            valor_presente)

ciclo = capital_final(1000, 0.10, 20)
formula = interes_compuesto(1000, 0.10, 20)
print(math.isclose(ciclo, formula))

print(round(valor_presente(formula, 0.10, 20), 2))
