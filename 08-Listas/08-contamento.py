lista = ["A", "B", "H", "F", "B", "E", "H"]

contador = 0

elemento = input("Digite qual elemento você quer contar")

# Ao invés de utilizar um loop para percorrer a lista e contar quantas vezes o elemento aparece, podemos utilizar o método "count()" da lista, que retorna o número de ocorréncias de um elemento na lista. O método "count()" recebe como parâmetro o elemento que queremos contar e retorna o número de vezes que ele aparece na lista.
# for item in lista:
#     if item == elemento:
#         contador += 1

print(f"O elemento {elemento} foi encontrado { lista.count(elemento) } vezes.")

