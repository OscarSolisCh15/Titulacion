"""Pago esperado de una perdida discreta."""

from actuaria_tools import pago_siniestro


def pago_esperado(distribucion, d, u):
    """Suma de pago por probabilidad sobre parejas (x, p).

    >>> pago_esperado([(0, 0.5), (30, 0.5)], 10, 50)
    10.0
    """
    if abs(sum(p for x, p in distribucion) - 1) > 1e-9:
        raise ValueError("las probabilidades deben sumar 1")
    return sum(pago_siniestro(x, d, u) * p for x, p in distribucion)


if __name__ == "__main__":
    modelo = [(0, 0.80), (3000, 0.10), (20000, 0.07), (80000, 0.03)]
    print(f"{pago_esperado(modelo, 5000, 50000):,.2f}")
