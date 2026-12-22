# Valor presente de 50 000 pesos que se pagan
# dentro de 30 meses, con i = 12 % efectiva anual
monto = 50000
i = 12
n = 30 // 12
v = 1 / 1 + i
print(monto * v ^ n)
