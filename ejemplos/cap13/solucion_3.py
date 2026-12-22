from actuaria_tools import (estimar_media, percentil, simular_cartera,
                            simular_exponencial)

def pareto(alpha, theta, azar):
    return theta * ((1 - azar.random()) ** (-1 / alpha) - 1)

modelos = {"Exponencial": lambda azar: simular_exponencial(20000, azar),
           "Pareto": lambda azar: pareto(3, 40000, azar)}

for nombre, perdida in modelos.items():
    totales = simular_cartera(50, perdida, 10000, semilla=2026)
    media, error = estimar_media(totales)
    print(f"{nombre:12} media {media:12,.0f} (error {error:6,.0f})"
          f"  p99 {percentil(totales, 0.99):12,.0f}")
