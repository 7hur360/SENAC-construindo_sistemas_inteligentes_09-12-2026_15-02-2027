my_list = ["um", "dois", "três", "quatro", "cinco", "seis", "sete"]

i = 0
while i < len(my_list):
    my_list[i] = my_list[i].strip().lower()
    i += 1

    print(my_list)

# for item in my_list:
#     print(item)

# elemento = input("digite qual item deseja remover da lista: ")

# print(my_list[0])

# if elemento in my_list:
#     my_list.remove(elemento)
#     print(f"o item {elemento} foi removido da lista!")

#     print(f"Lista após a remoção: {my_list}")

for item in my_list:
    print(item)

elemento = input("\nDigite os items que deseja remover, separados por vírgula: ")

# A função "split()" divide uma string em uma lista de substrings com base em um delimitador especificado. No caso, o delimitador é a vírgula seguida de um espaço (", "). Isso significa que a string será dividida em partes sempre que encontrar uma vírgula seguida de um espaço, criando uma lista de elementos separados.
elementos = elemento.split(", ")

for e in elementos:

    # O método "strip()" remove espaços em branco no início e no final da string. Isso é útil para garantir que a comparação seja feita corretamente, mesmo que o usuário tenha digitado espaços extras antes ou depois do item.
    if e.strip() in my_list:
        my_list.remove(e.strip())
        print(f"O item '{e.strip()}' foi removido da lista!")
    else:
        print(f"O item '{e.strip()}' não está na lista.")