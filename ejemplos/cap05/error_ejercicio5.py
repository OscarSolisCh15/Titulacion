# Prima de toda la cartera y prima despues de dar de baja A-003
claves = ["A-001", "A-002", "A-003"]
primas = {"A-001": 4200, "A-002": 6100, "A-003": 5300}

vigentes = primas
del vigentes["A-003"]

total = 0
for k in range(1, len(claves)):
    total = total + primas.get(claves[k], 0)

print("Toda la cartera:", total)
print("Sin A-003:", sum(vigentes.values()))
