poliza = {"clave": "A-001", "x": 34, "d": 5000, "u": 50000,
          "P": 4200, "vigente": True}

print(poliza["P"])
poliza["P"] = 4400              # cambia un valor
poliza["zona"] = "centro"       # agrega un campo
print(poliza["P"], poliza["zona"])
print("vigente" in poliza)
