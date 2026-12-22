from actuaria_tools import tasa_efectiva

print(f"24 % trimestral: {tasa_efectiva(0.24, 4):.2%}")
print(f"23.5 % mensual:  {tasa_efectiva(0.235, 12):.2%}")
print(f"26 % efectiva:   {0.26:.2%}")
