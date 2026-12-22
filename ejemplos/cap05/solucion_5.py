primas = {"A-001": 4200, "A-002": 6100, "A-003": 5300}

vigentes = dict(primas)         # copia
del vigentes["A-003"]

print("Toda la cartera:", sum(primas.values()))
print("Sin A-003:", sum(vigentes.values()))
