from actuaria_tools import interes_compuesto

print(f"{interes_compuesto(10000, 0.10, 3):,.2f}")
print(f"{interes_compuesto(C=10000, i=0.10, n=3):,.2f}")
print(f"{interes_compuesto(n=3, C=10000, i=0.10):,.2f}")
