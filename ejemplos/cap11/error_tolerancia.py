a, b = 0.0, 1.0
vueltas = 0
while b - a > 1e-20:              # menos que la precision de un float
    medio = (a + b) / 2
    if medio ** 2 > 0.5:
        b = medio
    else:
        a = medio
    vueltas = vueltas + 1
    if vueltas == 10000:
        print("Sigue despues de", vueltas, "vueltas")
        print("Ancho del intervalo:", b - a)
        break
