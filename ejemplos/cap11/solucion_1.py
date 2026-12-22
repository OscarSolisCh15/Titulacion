from actuaria_tools import tasa_efectiva, tir

def costo_anual(credito):
    return tasa_efectiva(12 * tir(credito), 12)

pagos = [-1000] * 12
print(f"Sin comision: {costo_anual([10000] + pagos):.2%}")
print(f"Con comision: {costo_anual([10000 - 300] + pagos):.2%}")
