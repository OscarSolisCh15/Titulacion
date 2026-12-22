from cartera_ejemplo import polizas

def pago_maximo(p):
    return p["u"] - p["d"]

vigentes = [p for p in polizas if p["vigente"]]
mayor = max(vigentes, key=pago_maximo)

print(f"Un siniestro total por poliza: {sum(pago_maximo(p) for p in vigentes):,}")
print(mayor["clave"], f"{pago_maximo(mayor):,}")
