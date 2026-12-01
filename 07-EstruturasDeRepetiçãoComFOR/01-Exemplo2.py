

# For com range e 1 argumento

# significa que o range vai repetir 5 vezes, iniciando pelo 0, ou seja, {0, 1, 2, 3, 4}
for numero in range (5):
    print(numero, sep=" ", end=" ")

# SEMPRE COMEÇA PELO 0, SE NÃO FOR ESPECIFICADO O INÍCIO, E SEMPRE TERMINA NO NÚMERO ANTERIOR AO FINAL, SE NÃO FOR ESPECIFICADO O FINAL.

for numero in range (5):
    print(numero, end=", ")

# For com dois argumentos

# significa que o range vai repetir 5 vezes, começando pelo 0, ou seja, {0, 1, 2, 3, 4}, porém imprime a partir do 1, sendo assim, vai aparecer apenas {1, 2, 3, 4}

for numero in range (1, 5):
    print(numero, end=" ")

# for com 3 argumentos
