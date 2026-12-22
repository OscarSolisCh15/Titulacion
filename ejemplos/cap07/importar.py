import actuaria_tools
import actuaria_tools.tasas as tasas
from actuaria_tools import tasa_efectiva

print(round(actuaria_tools.tasa_efectiva(0.36, 12), 4))
print(round(tasas.tasa_efectiva(0.36, 12), 4))
print(round(tasa_efectiva(0.36, 12), 4))
