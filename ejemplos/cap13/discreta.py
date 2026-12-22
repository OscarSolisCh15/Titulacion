import random

def simular_siniestros(azar):
    uniforme = azar.random()
    if uniforme < 0.6:
        return 0
    elif uniforme < 0.9:
        return 1
    else:
        return 2

azar = random.Random(2026)
valores = [simular_siniestros(azar) for k in range(10000)]
for n in (0, 1, 2):
    print(n, valores.count(n) / len(valores))
print("Promedio:", sum(valores) / len(valores))
