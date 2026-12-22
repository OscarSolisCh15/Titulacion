from actuaria_tools import duracion, vpn

bono = [0, 80, 80, 80, 80, 1080]
i = 0.08
precio = vpn(bono, i)
D = duracion(bono, i)
modificada = D / (1 + i)

print(f"Precio: {precio:,.2f}   duracion: {D:.4f} anios")
estimado = precio * (1 - modificada * 0.01)
print(f"Al 9 %, estimado: {estimado:,.2f}   exacto: {vpn(bono, 0.09):,.2f}")
