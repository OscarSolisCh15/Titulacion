from actuaria_tools import pago_siniestro

def pago_coaseguro(X, d, u, alpha):
    if alpha <= 0 or alpha > 1:
        raise ValueError("alpha debe estar entre 0 y 1")
    return alpha * pago_siniestro(X, d, u)

print(pago_coaseguro(3000, 5000, 50000, 0.80))
print(pago_coaseguro(20000, 5000, 50000, 0.80))
print(pago_coaseguro(80000, 5000, 50000, 0.80))
