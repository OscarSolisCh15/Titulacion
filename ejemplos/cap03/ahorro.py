from actuaria_tools import valor_futuro_pagos

R = 2000
i = 0.09 / 12
n = 10 * 12

total = valor_futuro_pagos(R, i, n)
print(f"Saldo al final: {total:,.2f}")
print(f"Depositado:     {R * n:,.2f}")
print(f"Intereses:      {total - R * n:,.2f}")
