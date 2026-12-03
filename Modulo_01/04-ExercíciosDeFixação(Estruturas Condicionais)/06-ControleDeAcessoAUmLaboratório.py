# Um laboratório de tecnologia possui equipamentos que só podem ser utilizados por pessoas autorizadas.

# Solicite:

# Idade.
# Se a pessoa é aluno matriculado (sim ou nao).
# Se possui autorização do professor (sim ou nao).
# Se o laboratório está disponível (sim ou nao).
# O acesso será permitido quando:

# O laboratório estiver disponível.
# A pessoa tiver pelo menos 16 anos.
# A pessoa for matriculada ou possuir autorização do professor.
# Requisitos: Utilize and e or e apresente uma mensagem indicando se o acesso foi permitido ou negado.

idade = int(input("Digite sua idade: "))
aluno = input("Você é aluno matriculado? (sim/nao): ")
autorizacao = input("Você possui autorização do professor? (sim/nao): ")
disponivel = input("O laboratório está disponível? (sim/nao): ")

if disponivel == "sim" and idade >= 16 and (aluno == "sim" or autorizacao == "sim"):
    print("Acesso permitido.")
else:
    print("Acesso negado.")

    