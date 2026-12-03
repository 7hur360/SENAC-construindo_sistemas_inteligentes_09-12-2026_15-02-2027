# A palavra while significa enquanto.

# Ela permite executar um bloco de código enquanto determinada condição for verdadeira (True).

# Sintaxe:

# while condicao:
    # Instruções repetidas

# Exemplo

contador = 1
while contador <= 5:
    print(contador)
    contador += 1

print("Fim!")

# Saída:

# 1
# 2
# 3
# 4
# 5
# Fim!

# Como funciona?

# Criamos um contador com valor inicial 1.
# O while verifica se o contador é menor ou igual a 5.
# Se a condição for verdadeira, apresenta o número.
# contador += 1 aumenta o contador em uma unidade.
# O processo se repete até que a condição seja falsa.
# Observe:

# Repetição     Contador     Condição <= 5
# 1ª	        1	         True
# 2ª	        2	         True
# 3ª	        3	         True
# 4ª	        4	         True
# 5ª	        5	         True
# Final	        6	         False

# Quando o contador chega a 6, o while termina.

# Importante: assim como no if, a indentação 
# determina quais instruções pertencem ao while.