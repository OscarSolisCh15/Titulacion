def prima(frecuencia, severidad_media, theta=0):
    """Prima pura con recargo relativo de seguridad theta.

    >>> prima(0.5, 1000)
    500.0
    >>> prima(0.5, 1000, theta=0.25)
    625.0
    """
    if frecuencia < 0 or severidad_media < 0 or theta < 0:
        raise ValueError("los datos no pueden ser negativos")
    return (1 + theta) * frecuencia * severidad_media

print(f"{prima(0.08, 25000):,.2f}")
print(f"{prima(0.08, 25000, theta=0.15):,.2f}")
