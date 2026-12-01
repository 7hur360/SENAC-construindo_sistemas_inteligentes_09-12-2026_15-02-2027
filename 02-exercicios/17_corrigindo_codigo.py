# O programa abaixo deveria mostrar o nome de um curso, o valor da mensalidade e se a matrícula está ativa, mas contém erros:

# nome curso = "Python básico"
# mensalidade = 89,90
# matricula_ativa = true

# print("Curso:", nome_curso)
# print("Mensalidade:", Mensalidade)
# print("Matrícula ativa:", matricula_ativa)

# Reescreva o código corrigindo:

# 1. o nome da variável que contém um espaço;
# 2. a escrita do número decimal;
# 3. a escrita do valor booleano;
# 4. a diferença entre maiúsculas e minúsculas no nome da variável.

# Para cada correção, escreva um comentário explicando a regra da aula que foi aplicada. Ao final, mostre também type(mensalidade) para verificar se o valor é um float.

# -

# Correção 1: variáveis em Python não podem ter espaço; usa-se snake_case
nome_curso = "Python básico"

# Correção 2: o separador decimal em Python é o ponto (.), não a vírgula
mensalidade = 89.90

# Correção 3: valores booleanos em Python usam letra maiúscula inicial (True / False)
matricula_ativa = True

print("Curso:", nome_curso)

# Correção 4: nomes de variáveis são case-sensitive; a variável foi definida como "mensalidade" (minúsculo)
print("Mensalidade:", mensalidade)

print("Matrícula ativa:", matricula_ativa)

# Verificação do tipo
print(type(mensalidade))   