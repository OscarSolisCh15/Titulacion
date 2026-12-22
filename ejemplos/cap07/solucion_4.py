"""Interes simple."""


def interes_simple(C, i, n):
    """Monto de C a interes simple.

    >>> interes_simple(1000, 0.25, 2)
    1500.0
    """
    return C * (1 + i * n)


def main():
    C, i, n = 1000, 0.10, 3        # en C++ se pedian con cin
    print(f"Monto: {interes_simple(C, i, n):,.2f}")


if __name__ == "__main__":
    main()
