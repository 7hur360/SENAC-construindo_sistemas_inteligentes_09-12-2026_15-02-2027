# notas = []

# for numero in range(1, 5):
#     print("Nota número:", numero)
#     nota = float(input("Digite uma nota de 0 a 10: "))

#     while nota < 0 or nota > 10:
#         nota = float(input("Nota inválida. Digite de 0 a 10: "))

#     notas.append(nota)

# total = 0
# aprovadas = 0

# for nota in notas:
#     total += nota

#     if nota >= 7:
#         aprovadas += 1

# media = total / len(notas)

# print("Notas registradas:", notas)
# print("Média:", media)
# print("Notas a partir de 7:", aprovadas)

# ===

notas = []

for numero in range(1, 5):
    nota = float(input("Digite uma nota entre 0 e 10: "))

    while nota < 0 or nota > 10:
        nota = float(input("Nota inválida. Digite uma nota entre 0 e 10: "))

    notas.append(nota)

total = 0
aprovadas = 0

for nota in notas:
    total += nota

    if nota >= 7:
        aprovadas += 1

media = total / len(notas)
print(f"Total de notas registradas: {len(notas)}")
print(f"Média: {media:.2f}")
print(f"Total de notas aprovadas: {aprovadas}")


print("Média:", media)
print("Notas a partir de 7:", aprovadas)

