# Comece com ["Ana", "Bruno", "Ana", "Carla"]. Leia um nome e remova apenas sua primeira ocorrência, se existir. Caso contrário, mostre uma mensagem. Ao final, apresente a lista e a quantidade restante.

# Teste com Ana e com um nome ausente em execuções separadas.

nomes = ["Ana", "Bruno", "Ana", "Carla"]
nomeParaRemover = input("Digite o nome a ser removido: ")


if nomeParaRemover in nomes:
    nomes.remove(nomeParaRemover)
    print(f"A primeira ocorrência de '{nomeParaRemover}' foi removida.")

else:
    print(f"O nome '{nomeParaRemover}' não foi encontrado na lista.")
print(f"Lista atualizada: {nomes}")
print(f"Quantidade restante de nomes na lista: {len(nomes)}")