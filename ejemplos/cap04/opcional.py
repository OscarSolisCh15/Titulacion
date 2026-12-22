from actuaria_tools import interes_compuesto, tasa_efectiva

def monto_nominal(C, i_m, n, m=12):
    i = tasa_efectiva(i_m, m)
    return interes_compuesto(C, i, n)

print(f"Mensual:    {monto_nominal(10000, 0.36, 1):,.2f}")
print(f"Trimestral: {monto_nominal(10000, 0.36, 1, m=4):,.2f}")
