i = (1 + 0.36 / 12) ** 12 - 1

print(i)
print(f"Tasa efectiva: {i:.4f}")
print(f"Tasa efectiva: {i:.2%}")
print(f"Interes de un anio: {10000 * i:,.2f} pesos")
