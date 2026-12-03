# Desenvolva um caixa eletrônico simples com saldo inicial de R$ 500.00.

# O programa deverá apresentar o seguinte menu:

# === CAIXA ELETRÔNICO ===
# 1 - Consultar saldo
# 2 - Depositar dinheiro
# 3 - Sacar dinheiro
# 0 - Sair

# Regras:

# O menu deverá continuar funcionando até que o usuário escolha sair.
# Depósitos e saques devem possuir valores maiores que zero.
# Não será permitido sacar mais dinheiro do que existe na conta.
# O saldo deverá ser atualizado após depósitos e saques válidos.
# Opções inválidas devem apresentar uma mensagem de erro.

# Desafio adicional: conte quantos depósitos e saques foram realizados durante a execução.

saldo = 500.00
depositos = 0
saques = 0

while True:
    print("=== CAIXA ELETRÔNICO ===")
    print("1 - Consultar saldo")
    print("2 - Depositar dinheiro")
    print("3 - Sacar dinheiro")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print(f"Saldo atual: R$ {saldo:.2f}")
    elif opcao == "2":
        valor_deposito = float(input("Digite o valor a ser depositado: "))
        if valor_deposito > 0:
            saldo += valor_deposito
            depositos += 1
            print(f"Depósito de R$ {valor_deposito:.2f} realizado com sucesso.")
        else:
            print("Valor de depósito inválido. Deve ser maior que zero.")
    elif opcao == "3":
        valor_saque = float(input("Digite o valor a ser sacado: "))
        if valor_saque > 0:
            if valor_saque <= saldo:
                saldo -= valor_saque
                saques += 1
                print(f"Saque de R$ {valor_saque:.2f} realizado com sucesso.")
            else:
                print("Saldo insuficiente para realizar o saque.")
        else:
            print("Valor de saque inválido. Deve ser maior que zero.")
    elif opcao == "0":
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida. Tente novamente.")

