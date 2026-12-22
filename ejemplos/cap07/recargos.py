"""Prima con recargo de seguridad."""


def prima_recargada(P, theta):
    return P * (1 + theta)


print("Nombre del modulo:", __name__)

if __name__ == "__main__":
    print("Prueba:", prima_recargada(1000, 0.25))
