# Leia seis números inteiros e guarde todos em uma lista. Mostre a lista, a soma, a média, o maior e o menor valor.

# Teste com 3, -2, 0, 7, 7, -3: soma 12, média 2.0, maior 7 e menor -3.

numeros = []

for i in range(6):
    numero = int(input("Digite um número inteiro: "))
    numeros.append(numero)

print("Lista de números:", numeros)

# "sum" calcula a soma dos elementos da lista
print("Soma:", sum(numeros))

# Para calcular a média foi utilizado "sum" dividido pela quantidade de elementos da lista, obtida com "len".
print("Média:", sum(numeros) / len(numeros)) 

# "max" retorna o maior valor e "min" retorna o menor valor.
print("Maior valor:", max(numeros))

# "min" retorna o menor valor.
print("Menor valor:", min(numeros))

