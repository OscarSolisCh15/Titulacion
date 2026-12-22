def pago_poliza(X, d, u, causa, vigente):
    if vigente and (causa == "robo" or causa == "asalto"):
        if X <= d:
            return 0
        elif X < u:
            return X - d
        else:
            return u - d
    else:
        return 0

print(pago_poliza(80000, 5000, 50000, "sismo", True))
print(pago_poliza(80000, 5000, 50000, "robo", True))
print(pago_poliza(80000, 5000, 50000, "asalto", False))
