import doctest
from actuaria_tools import riesgo

import gastos

print(doctest.testmod(riesgo).failed, "fallas en riesgo")
print(doctest.testmod(gastos).failed, "fallas en gastos")
