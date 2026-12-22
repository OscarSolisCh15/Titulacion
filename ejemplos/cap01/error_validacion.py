def tasa_efectiva(i_m, m):
    if m < 1:
        raise ValueError("m debe ser al menos 1")
    return (1 + i_m / m) ** m - 1

print(f"{tasa_efectiva(0.36, 12):.2%}")
print(f"{tasa_efectiva(12, 0.36):.2%}")    # argumentos invertidos
