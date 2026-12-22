from actuaria_tools import interes_compuesto

def interes_mixto(C, i, n):
    enteros = n // 1
    fraccion = n % 1
    return interes_compuesto(C, i, enteros) * (1 + i * fraccion)

for n in (2, 2.5, 3):
    print(f"{n:3}: {interes_mixto(10000, 0.12, n):,.2f}"
          f"  {interes_compuesto(10000, 0.12, n):,.2f}")
