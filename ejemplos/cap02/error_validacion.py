def pago_siniestro(X, d, u):
    if X < 0 or d < 0:
        raise ValueError("X y d no pueden ser negativos")
    if u <= d:
        raise ValueError("u debe ser mayor que d")
    if X <= d:
        return 0
    elif X < u:
        return X - d
    else:
        return u - d

print(pago_siniestro(80000, 5000, 50000))
print(pago_siniestro(80000, 50000, 5000))    # d y u invertidos
