def valor_presente(monto, i, n):
    v = 1 / (1 + i)            # factor de descuento
    return monto * v ** n      # devuelve, no imprime

total = (valor_presente(5000, i=0.08, n=2)
         + valor_presente(8000, i=0.08, n=3))
print(f"{total:,.2f}")
