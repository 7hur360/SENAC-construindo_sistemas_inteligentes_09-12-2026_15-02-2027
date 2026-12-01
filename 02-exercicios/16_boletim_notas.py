# Um aluno recebeu as notas 7.5, 8.0 e 9.5 em três atividades de mesmo peso.

# 1. Guarde o nome do aluno e cada nota em variáveis separadas.
# 2. Calcule a soma das notas em uma variável soma_notas.
# 3. Calcule a média dividindo a soma pela quantidade de atividades.
# 4. Mostre o nome, as três notas e a média.
# 5. Troque apenas a segunda nota por 6.5 no código e execute novamente.

# O programa deve recalcular a média a partir das variáveis. 
# Não escreva a média pronta no código. 
# Não é necessário informar aprovação ou reprovação.


# Variáveis
aluno = "Maria"
nota1 = 7.5
nota2 = 8.0
nota3 = 9.5

# Cálculos
soma_notas = nota1 + nota2 + nota3 #Cálculo a soma das notas
media = soma_notas / 3 #Cálculo da média dividindo a soma pela quantidade de atividades

# Saída
print(f"Aluno: {aluno}")
print(f"Nota 1: {nota1}")
print(f"Nota 2: {nota2}")
print(f"Nota 3: {nota3}")
print(f"Média: {media}")   

# --- Agora trocando apenas a segunda nota por 6.5:

# Variáveis
aluno = "Maria"
nota1 = 7.5
nota2 = 6.5
nota3 = 9.5

# Cálculos
soma_notas = nota1 + nota2 + nota3
media = soma_notas / 3

# Saída
print(f"Aluno: {aluno}")
print(f"Nota 1: {nota1}")
print(f"Nota 2: {nota2}")
print(f"Nota 3: {nota3}")
print(f"Média: {media}")   