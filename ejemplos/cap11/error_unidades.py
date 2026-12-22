from actuaria_tools import tasa_efectiva, tir

credito = [10000] + [-1000] * 12      # doce pagos mensuales
i = tir(credito)
print(f"TIR:             {i:.2%}")    # es mensual
print(f"Nominal anual:   {12 * i:.2%}")
print(f"Efectiva anual:  {tasa_efectiva(12 * i, 12):.2%}")
