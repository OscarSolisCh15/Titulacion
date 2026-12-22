C = 100000
i = 0.11     # efectiva anual

print(f"Ana:   {C * (1 + i) ** 1.5:,.2f}")
print(f"Bruno: {C * (1 + i / 12) ** 18:,.2f}")
print(f"Carla: {C * (1 + 0.0087) ** 18:,.2f}")
