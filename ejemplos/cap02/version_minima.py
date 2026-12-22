def pago_siniestro(X, d, u):
    if X <= d:
        return 0
    elif X < u:
        return X - d
    else:
        return u - d

print(pago_siniestro(3000, 5000, 50000))
print(pago_siniestro(20000, 5000, 50000))
print(pago_siniestro(80000, 5000, 50000))
print(pago_siniestro(80000, 50000, 5000))    # d y u invertidos
