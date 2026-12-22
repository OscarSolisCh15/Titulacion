from actuaria_tools import interes_compuesto

def desglose(C, i, n):
    monto = interes_compuesto(C, i, n)
    return monto, monto - C

monto, intereses = desglose(100000, 0.11, 1.5)
print(f"Monto:     {monto:,.2f}")
print(f"Intereses: {intereses:,.2f}")
