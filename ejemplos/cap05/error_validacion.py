def portafolio_polizas(polizas):
    portafolio = {}
    for poliza in polizas:
        clave = poliza["clave"]
        if clave in portafolio:
            raise ValueError(f"clave repetida: {clave}")
        portafolio[clave] = poliza
    return portafolio

polizas = [{"clave": "A-001", "P": 4200},
           {"clave": "A-002", "P": 6100},
           {"clave": "A-001", "P": 9900}]     # clave repetida

portafolio = portafolio_polizas(polizas)
