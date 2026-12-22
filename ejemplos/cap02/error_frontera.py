def clasificar(X, d, u):
    if X < d:
        return "sin pago"
    elif X > d and X < u:
        return "pago parcial"
    elif X > u:
        return "pago maximo"

print(clasificar(20000, 5000, 50000))
print(clasificar(5000, 5000, 50000))     # X igual a d
