from actuaria_tools import factor_acumulacion

def factor_pagos(i, n, anticipados=False):
    if i == 0:
        return n
    factor = (factor_acumulacion(i, n) - 1) / i
    if anticipados:
        factor = factor * (1 + i)
    return factor

print(f"{2000 * factor_pagos(0.0075, 120):,.2f}")
print(f"{2000 * factor_pagos(0.0075, 120, anticipados=True):,.2f}")
print(factor_pagos(0, 12))
