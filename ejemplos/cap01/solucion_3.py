from actuaria_tools import tasa_efectiva, tasa_nominal

i = tasa_efectiva(0.108, 12)
print(f"Efectiva anual:     {i:.4%}")
print(f"Nominal trimestral: {tasa_nominal(i, 4):.4%}")
