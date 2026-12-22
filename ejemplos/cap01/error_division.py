i = 0.40
meses = 18

print(f"{10000 * (1 + i) ** (meses // 12):,.2f}")    # incorrecto
print(f"{10000 * (1 + i) ** (meses / 12):,.2f}")     # correcto
