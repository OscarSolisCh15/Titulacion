def agregar_intereses(C, i):
    C = C * (1 + i)
    return C

C = 1000
nuevo = agregar_intereses(C, 0.10)
print(round(nuevo, 2))
print(C)
