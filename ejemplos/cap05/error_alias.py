primas = [4200, 6100, 5300]
con_aumento = primas            # no es una copia
con_aumento[0] = 9999
print(primas)

primas = [4200, 6100, 5300]
con_aumento = list(primas)      # copia
con_aumento[0] = 9999
print(primas)
