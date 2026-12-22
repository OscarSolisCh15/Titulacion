flujos = [-100000, 20000, 30000, 40000, 30000]
i = 0.08

mal = 0
t = 1                             # como en for (int t = 1; ...)
for R in flujos:
    mal = mal + R / (1 + i) ** t
    t = t + 1

bien = sum(R / (1 + i) ** t for t, R in enumerate(flujos))
print(f"{mal:,.2f}")
print(f"{bien:,.2f}")
