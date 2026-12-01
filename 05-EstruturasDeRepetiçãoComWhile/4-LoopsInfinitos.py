# Um loop infinito acontece quando a condição de repetição nunca se torna falsa.

# Exemplo:

# contador = 1

# while contador <= 5:
#     print(contador)

# Nesse exemplo, o contador nunca aumenta. Portanto, a condição contador <= 5 será sempre verdadeira.

# O programa continuará mostrando 1 indefinidamente.

# Para evitar isso, precisamos garantir que a condição possa se tornar falsa.

contador = 1

while contador <= 5:
    print(contador)
    contador += 1

# Dica: para interromper uma execução que ficou presa em um loop infinito, normalmente utilizamos Ctrl + C no terminal.