flujos = [-100000, 20000, 30000, 40000, 30000]

for t, R in enumerate(flujos):
    print(f"t = {t}: {R:9,}")

print("Suma sin descontar:", sum(flujos))
