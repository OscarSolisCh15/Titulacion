from actuaria_tools import tasa_efectiva

for m in (1, 2, 4, 12, 365):
    print(f"m = {m:3}: {tasa_efectiva(0.36, m):.4%}")
