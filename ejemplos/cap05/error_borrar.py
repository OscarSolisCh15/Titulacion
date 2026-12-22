montos = [3000, 0, 0, 20000]
for X in montos:
    if X == 0:
        montos.remove(X)        # modifica lo que recorre
print(montos)

montos = [3000, 0, 0, 20000]
print([X for X in montos if X > 0])
