import random
from statistics import fmean
from actuaria_tools import pago_siniestro
from modelo import d, pago, theta, u

azar = random.Random(2026)
print("Pago de la perdida media:", pago_siniestro(theta, d, u))
print("Media de los pagos:", round(fmean(pago(azar) for k in range(100000))))
