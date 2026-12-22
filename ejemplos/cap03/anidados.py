print("  n      4%      8%     12%")
for n in (5, 10, 20):
    print(f"{n:3}", end="")
    for i in (0.04, 0.08, 0.12):
        print(f"{(1 + i) ** n:8.4f}", end="")
    print()
