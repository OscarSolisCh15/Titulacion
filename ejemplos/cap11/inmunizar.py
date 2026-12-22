from actuaria_tools import convexidad, duracion, vpn

i = 0.08
pasivo = [0, 0, 0, 0, 0, 500000]
L = vpn(pasivo, i)

w = (10 - 5) / (10 - 3)             # peso del bono a 3 anios
A3 = w * L * (1 + i) ** 3
A10 = (1 - w) * L * (1 + i) ** 10
activo = [0, 0, 0, A3, 0, 0, 0, 0, 0, 0, A10]

print(f"Pagos del activo: {A3:,.2f} y {A10:,.2f}")
print(f"Valor presente: {vpn(activo, i):,.2f}  {L:,.2f}")
print(f"Duracion:       {duracion(activo, i):.4f}  {duracion(pasivo, i):.4f}")
print(f"Convexidad:     {convexidad(activo, i):.4f}  {convexidad(pasivo, i):.4f}")

print("\n   i    inmunizado     solo bono a 10")
solo10 = [0] * 10 + [L * (1 + i) ** 10]
for j in (0.06, 0.07, 0.08, 0.09, 0.10):
    a = round(vpn(activo, j) - vpn(pasivo, j), 2) + 0.0
    b = round(vpn(solo10, j) - vpn(pasivo, j), 2) + 0.0
    print(f"{j:4.0%} {a:12,.2f} {b:18,.2f}")
