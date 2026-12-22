from cartera_ejemplo import polizas

poliza = polizas[0]
poliza["vigencia"] = False      # el campo se llama "vigente"
print(poliza["vigente"])
print(list(poliza))
