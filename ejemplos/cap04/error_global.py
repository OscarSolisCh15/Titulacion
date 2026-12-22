i = 0.10

def monto_a_plazo(C, n):
    return C * (1 + i) ** n         # i no es parametro

print(f"{monto_a_plazo(1000, 2):,.2f}")
i = 0.05
print(f"{monto_a_plazo(1000, 2):,.2f}")
