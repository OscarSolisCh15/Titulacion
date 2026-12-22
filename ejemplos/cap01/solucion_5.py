monto = 50000
i = 0.12               # decimal, no 12
n = 30 / 12            # division con decimales
v = 1 / (1 + i)        # parentesis en el denominador
print(f"{monto * v ** n:,.2f}")    # potencia con **
