from cartera_ejemplo import polizas

vigentes = [p for p in polizas if p["vigente"]]
primas = [p["P"] for p in vigentes]

print(len(vigentes), "polizas vigentes")
print(primas)
print("Prima total:", sum(primas))
