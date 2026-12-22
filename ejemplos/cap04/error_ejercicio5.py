# Valor presente total de dos pagos: 5000 pesos en 2 anios
# y 8000 en 3 anios, con i = 8 % efectiva anual
def valor_presente(monto, i, n):
    v = 1 + i
    print(monto * v ** n)

total = valor_presente(5000, 2, 0.08) + valor_presente(8000, 3, 0.08)
print(total)
