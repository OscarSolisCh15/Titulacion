i_m = 0.36
m = 12

print(f"{1 + i_m / m ** m - 1:.2%}")      # incorrecto
print(f"{(1 + i_m / m) ** m - 1:.2%}")    # correcto
