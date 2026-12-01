# Podemos percorrer uma lista e guardar em outra apenas os valores que atendem a uma condição:

numeros = [5, -2, 0, 8, -1, 8]
positivos = []

for numero in numeros:
    if numero > 0:
        positivos.append(numero)

print("Originais:", numeros)   # [5, -2, 0, 8, -1, 8]
print("Positivos:", positivos)  # [5, 8, 8]

# O zero não entra na nova lista, pois a condição é numero > 0. Os valores repetidos e sua ordem são preservados.

