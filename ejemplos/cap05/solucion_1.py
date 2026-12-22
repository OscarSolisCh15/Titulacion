from cartera_ejemplo import polizas

def promedio(valores):
    if len(valores) == 0:
        raise ValueError("no hay datos que promediar")
    return sum(valores) / len(valores)

vigentes = [p for p in polizas if p["vigente"]]
print("Edad promedio: ", promedio([p["x"] for p in vigentes]))
print("Prima promedio:", promedio([p["P"] for p in vigentes]))
