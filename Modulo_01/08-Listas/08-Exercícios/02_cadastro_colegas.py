# Leia quatro nomes e armazene-os em uma lista inicialmente vazia. Depois, mostre cada nome em uma linha, na ordem de cadastro. Nomes repetidos são permitidos.

nomes = []  # Lista inicialmente vazia

# "in range(4)" significa que o loop será executado 4 vezes, permitindo a entrada de 4 nomes.
for i in range(4):
    nome = input("Digite um nome: ")
    nomes.append(nome)  # Adiciona o nome à lista

# "for nome in nomes" percorre cada elemento da lista "nomes", possibilitando imprimir cada nome em uma linha separada."
for nome in nomes:
    print(nome)  # Mostra cada nome em uma linha

