from actuaria_tools import convexidad, duracion, vpn

bono = [0, 60, 60, 60, 60, 60, 60, 1060]
i, cambio = 0.09, 0.02
precio = vpn(bono, i)
v = duracion(bono, i) / (1 + i)
c = convexidad(bono, i)

lineal = precio * (1 - v * cambio)
cuadratica = precio * (1 - v * cambio + c * cambio ** 2 / 2)
print(f"Precio inicial: {precio:,.2f}")
print(f"Con duracion:   {lineal:,.2f}")
print(f"Con convexidad: {cuadratica:,.2f}")
print(f"Exacto:         {vpn(bono, i + cambio):,.2f}")
