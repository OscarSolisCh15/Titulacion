from actuaria_tools import indicadora

def comprobar(X):
    I_A = indicadora(X, 5000)
    I_B = indicadora(X, 50000)
    interseccion = int(X > 5000 and X > 50000)
    union = int(X > 5000 or X > 50000)
    print(X, interseccion == I_A * I_B, union == I_A + I_B - I_A * I_B)

comprobar(3000)
comprobar(20000)
comprobar(80000)
