# Em algumas situações, queremos manter um programa funcionando até que o usuário decida encerrá-lo.

# Para isso, podemos utilizar:

# while True: mantém a repetição ativa;
# break: interrompe a repetição imediatamente.
# Exemplo:

# while True:
#     resposta = input("Deseja continuar? (sim/nao): ")

#     if resposta == "nao":
#         break

#     print("Continuando...")

# print("Programa encerrado!")

# Como funciona?

# while True inicia uma repetição contínua.
# O usuário informa uma resposta.
# Se digitar "nao", o break encerra a repetição.
# Caso contrário, o programa continua executando.
# O break interrompe apenas o laço de repetição em que está sendo executado, não necessariamente o programa inteiro.

contador = 1
soma = 0

while contador <= 3:
    numero = int(input("Digite um número: "))

    soma += numero
    contador += 1

print("Soma total:", soma)