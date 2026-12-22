monto = 10000
i = 0
n = 0
while monto < 20000:
    monto = monto * (1 + i)
    n = n + 1
    if n == 100000:
        print("Van", n, "periodos y el monto es", monto)
        break
