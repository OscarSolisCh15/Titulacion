from cartera_ejemplo import polizas

primas = {}
for p in polizas:
    if p["vigente"]:
        primas[p["d"]] = primas.get(p["d"], 0) + p["P"]

for d in sorted(primas):
    print(f"Deducible {d:6,}: {primas[d]:,}")
