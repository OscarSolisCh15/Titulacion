# Pago de un siniestro por robo o asalto, con la poliza vigente
X = 80000
d = 5000
u = 50000
causa = "sismo"
vigente = True

if vigente and causa == "robo" or "asalto":
    if X > d:
        pago = X - d
    elif X > u:
        pago = u
else:
    pago = 0

print(pago)
