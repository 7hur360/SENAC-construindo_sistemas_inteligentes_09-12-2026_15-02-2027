# Um banco deseja automatizar a análise inicial de empréstimos.

# Solicite as seguintes informações:

# Salário mensal do cliente.
# Valor solicitado para empréstimo.
# Quantidade de parcelas.
# O empréstimo só poderá ser aprovado se todas as condições forem atendidas:

# O salário deve ser de pelo menos R$ 2.000,00.
# O valor solicitado não pode ultrapassar 10 vezes o salário.
# O valor de cada parcela não pode ultrapassar 30% do salário.
# A quantidade de parcelas deve estar entre 1 e 48.
# Caso alguma condição não seja atendida, informe que o empréstimo foi recusado.

# Desafio: Apresente o motivo da recusa.

# Considere um empréstimo sem juros, apenas para fins de exercício.

SalarioMes = float(input("Insira seu salário mensal: "))
Emprestimo = float(input("Insira o valor solicitado para empréstimo: "))
Parcelas = int(input("Insira a quantidade de parcelas: "))

if Emprestimo <= 1000.00:
    print("O valor solicitado deve ser maior que R$ 1.000,00.")

elif SalarioMes < 2000.00:
    print("O salário deve ser de pelo menos R$ 2.000,00.")

else:
    if Emprestimo > 10 * SalarioMes:
        print("O valor solicitado não pode ultrapassar 10 vezes o salário.")

    elif Parcelas > (SalarioMes * 30) / 100:
            print("O valor de cada parcela não pode ultrapassar 30% do salário: ")

    elif 1 <= Parcelas <= 48:
            print("O empréstimo foi aprovado.")

    else: print("O número de parcelas deve ser entre 1 e 48.")
    