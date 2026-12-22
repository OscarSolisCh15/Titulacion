"""Se ejecuta con: python -m actuaria_tools"""

from actuaria_tools import __version__
from actuaria_tools.verificacion import verificar

print("actuaria_tools", __version__)
for nombre, ejemplos in verificar().items():
    print(f"{nombre}: {ejemplos} ejemplos correctos")
