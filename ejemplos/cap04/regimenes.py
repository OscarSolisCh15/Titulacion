from actuaria_tools import interes_compuesto

def interes_simple(C, i, n):
    return C * (1 + i * n)

def tabla(regimen):
    for n in (0.5, 1, 2, 10):
        print(f"{n:4}: {regimen(1000, 0.10, n):9,.2f}")

print("Simple")
tabla(interes_simple)
print("Compuesto")
tabla(interes_compuesto)
