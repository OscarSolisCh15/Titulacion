def numero_pagos(saldo, i, R):
    if R <= saldo * i:
        raise ValueError("el pago no cubre los intereses")
    n = 0
    while saldo > 0:
        saldo = saldo * (1 + i) - R
        n = n + 1
    return n

print("Con 500:", numero_pagos(10000, 0.03, 500), "pagos")
print("Con 400:", numero_pagos(10000, 0.03, 400), "pagos")
print("Interes del primer mes:", round(10000 * 0.03, 2))
