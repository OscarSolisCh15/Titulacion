X = 80000
d = 5000
u = 50000

if X > d:            # tambien se cumple cuando X > u
    pago = X - d
elif X > u:          # nunca se alcanza
    pago = u - d
else:
    pago = 0

print(pago)
