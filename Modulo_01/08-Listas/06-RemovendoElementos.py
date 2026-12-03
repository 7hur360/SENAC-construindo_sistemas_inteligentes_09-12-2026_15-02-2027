lista = ["UM", "DOIS", "TRÊS", "TRÊS"]


lista.insert(0, "Zero")

print(f"Lista antes de remover: {lista}")

print("\n-------------------------------\n")

# O "remove" remove o elemento da lista, mas é necessário informar o elemento que será removido. Caso o elemento não exista na lista, será gerado um erro.
# O "remove também é possível utilizando o índice do elemento, mas nesse caso é necessário utilizar o comando "del" para remover o elemento da lista.
lista.remove("DOIS")

# O "pop" remove o elemento da lista de acordo com o índice informado. Caso não seja informado nenhum índice, o "pop" remove o último elemento da lista.
lista.pop(0)

lista.pop(-3) #Se o índice for negativo, o "pop" remove o elemento da lista a partir do final da lista. Ou seja, o índice -1 representa o último elemento da lista, o índice -2 representa o penúltimo elemento da lista e assim por adiante.   

print(f"Lista depois de remover: {lista}")