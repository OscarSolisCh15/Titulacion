C = 100000
i = 0.11     # efectiva anual

print(f"Calculo 1: {C * (1 + i) ** 1.5:,.2f}")
print(f"Calculo 2: {C * (1 + i / 12) ** 18:,.2f}")
print(f"Calculo 3: {C * (1 + 0.0087) ** 18:,.2f}")
