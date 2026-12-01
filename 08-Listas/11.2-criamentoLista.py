notas = [-2, 9.0, 3.5, -7.9, -3]
positivos = []
negativos = []

for item in notas:
    if item >= 0:
        positivos.append(item)
    else:
        negativos.append(item)

print("Lista original:", notas)
print("Lista de positivos:", positivos)
print("Lista de negativos:", negativos)

