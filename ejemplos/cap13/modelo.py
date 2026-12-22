# Cartera ficticia de 1000 polizas de auto
from actuaria_tools import pago_siniestro, simular_exponencial

lam = 50            # siniestros esperados al anio
theta = 20000       # perdida media
d = 5000            # deducible
u = 50000           # perdida maxima cubierta

def pago(azar):
    X = simular_exponencial(theta, azar)
    return pago_siniestro(X, d, u)
