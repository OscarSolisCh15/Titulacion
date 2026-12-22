from actuaria_tools import acumulacion, cartera, riesgo, tasas


def funciones_de(modulo):
    """Funciones escritas en el modulo, sin las importadas."""
    return [nombre for nombre, objeto in vars(modulo).items()
            if callable(objeto) and objeto.__module__ == modulo.__name__]


for modulo in (tasas, riesgo, acumulacion, cartera):
    nombres = funciones_de(modulo)
    print(modulo.__name__, len(nombres))

print(funciones_de(cartera))
