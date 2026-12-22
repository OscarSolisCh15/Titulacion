from actuaria_tools import simular_cartera
from modelo import pago

print([round(S) for S in simular_cartera(50, pago, 4, semilla=2026)])
print([round(S) for S in simular_cartera(-50, pago, 4, semilla=2026)])
