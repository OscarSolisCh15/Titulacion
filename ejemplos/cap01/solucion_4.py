def monto_simple(C, i, n):
    """Monto de C a interes simple i durante n periodos.

    >>> monto_simple(1000, 0.25, 2)
    1500.0
    """
    if n < 0:
        raise ValueError("n no puede ser negativo")
    return C * (1 + i * n)

print(f"{monto_simple(1000, 0.10, 1.5):,.2f}")
