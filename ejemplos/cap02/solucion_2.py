def pago_franquicia(X, d):
    if X > d:
        return X
    else:
        return 0

def pago_ordinario(X, d):
    if X > d:
        return X - d
    else:
        return 0

d = 5000
print("5000: ", pago_franquicia(5000, d), pago_ordinario(5000, d))
print("5001: ", pago_franquicia(5001, d), pago_ordinario(5001, d))
print("20000:", pago_franquicia(20000, d), pago_ordinario(20000, d))
