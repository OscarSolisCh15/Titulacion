from actuaria_tools import tir

def cambios_de_signo(flujos):
    """Cuantas veces cambian de signo los flujos distintos de cero.

    >>> cambios_de_signo([-1, 0, 2, -3])
    2
    """
    signos = [R > 0 for R in flujos if R != 0]
    return sum(1 for s, r in zip(signos, signos[1:]) if s != r)

inversion = [-100000, 20000, 30000, 40000, 30000]
mina = [-5000, 11600, -6720]
print(cambios_de_signo(inversion), cambios_de_signo(mina))
print(f"{tir(mina, 0, 0.16):.2%} y {tir(mina, 0.16, 1):.2%}")
