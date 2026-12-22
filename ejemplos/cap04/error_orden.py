from actuaria_tools import interes_compuesto

print(f"{interes_compuesto(10000, 3, 0.10):,.2f}")          # incorrecto
print(f"{interes_compuesto(10000, i=0.10, n=3):,.2f}")      # correcto
