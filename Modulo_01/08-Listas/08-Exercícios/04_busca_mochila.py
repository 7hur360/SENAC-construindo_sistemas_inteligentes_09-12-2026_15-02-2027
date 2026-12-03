# Use a lista ["corda", "água", "mapa", "água"]. Leia o nome de um item e informe se ele existe e quantas vezes aparece. Diferencie maiúsculas e minúsculas.

#Teste com água (duas ocorrências), mapa (uma) e lanterna (nenhuma).

itens = ["corda", "água", "mapa", "água"]
item = input("Digite o nome de um item: ")

# "for item in itens" percorre cada elemento da lista "itens", possibilitando imprimir cada nome em uma linha separada."
if item in itens:
    print(f"O item '{item}' existe na mochila.")
    print(f"Quantidade de ocorrências: {itens.count(item)}")

# "else", caso o item não esteja na lista, exibe uma mensagem informando que o item não existe na mochila.
else:
    print(f"O item '{item}' não existe na mochila.")

