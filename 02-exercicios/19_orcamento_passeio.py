# Uma turma com 20 alunos fará um passeio. 
# O ônibus custa R$ 600.00 para toda a turma. 
# Cada ingresso custa R$ 15.00 e cada lanche custa R$ 10.00 por aluno.

# Crie variáveis para os dados e calcule, em variáveis separadas:

# 1. o custo de todos os ingressos;
# 2. o custo de todos os lanches;
# 3. o custo total do passeio, incluindo o ônibus uma única vez;
# 4. o valor que cada aluno deverá pagar, dividindo o custo total igualmente.

# Mostre um relatório com a quantidade de alunos e todos os custos. 
# Depois altere a quantidade de alunos para 25 e execute novamente sem modificar as fórmulas.

# Para pensar: por que o custo total aumenta, mas o valor por aluno diminui?

# Dados
alunos = 20
custo_onibus = 600.00
preco_ingresso = 15.00
preco_lanche = 10.00

# Cálculos
custo_ingressos = alunos * preco_ingresso
custo_lanches = alunos * preco_lanche
custo_total = custo_onibus + custo_ingressos + custo_lanches
valor_por_aluno = custo_total / alunos

# Relatório
print(f"Alunos: {alunos}")
print(f"Custo dos ingressos: R$ {custo_ingressos:.2f}")
print(f"Custo dos lanches: R$ {custo_lanches:.2f}")
print(f"Custo total: R$ {custo_total:.2f}")
print(f"Valor por aluno: R$ {valor_por_aluno:.2f}")   

# --- Agora alterando apenas alunos = 25

# Dados
alunos = 25
custo_onibus = 600.00
preco_ingresso = 15.00
preco_lanche = 10.00

# Cálculos (fórmulas inalteradas)
custo_ingressos = alunos * preco_ingresso
custo_lanches = alunos * preco_lanche
custo_total = custo_onibus + custo_ingressos + custo_lanches
valor_por_aluno = custo_total / alunos

# Relatório
print(f"Alunos: {alunos}")
print(f"Custo dos ingressos: R$ {custo_ingressos:.2f}")
print(f"Custo dos lanches: R$ {custo_lanches:.2f}")
print(f"Custo total: R$ {custo_total:.2f}")
print(f"Valor por aluno: R$ {valor_por_aluno:.2f}")   