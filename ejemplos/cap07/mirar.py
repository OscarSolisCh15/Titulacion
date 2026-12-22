from actuaria_tools import riesgo

print(riesgo.__name__)
print([nombre for nombre in dir(riesgo) if not nombre.startswith("_")])
