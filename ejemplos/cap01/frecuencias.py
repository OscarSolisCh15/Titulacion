import math

i_m = 0.36
print(f"m =   1: {(1 + i_m / 1) ** 1 - 1:.4%}")
print(f"m =   2: {(1 + i_m / 2) ** 2 - 1:.4%}")
print(f"m =   4: {(1 + i_m / 4) ** 4 - 1:.4%}")
print(f"m =  12: {(1 + i_m / 12) ** 12 - 1:.4%}")
print(f"m = 365: {(1 + i_m / 365) ** 365 - 1:.4%}")
print(f"limite : {math.exp(i_m) - 1:.4%}")
