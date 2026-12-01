# Crie uma lista vazia e um menu com as opções:

# 1 - Adicionar pessoa ao final da fila
# 2 - Atender a primeira pessoa
# 3 - Mostrar a fila e sua quantidade de pessoas
# 0 - Sair

# Utilize append() para adicionar e pop(0) para atender. Antes de atender, verifique se há alguém na fila. Opções desconhecidas devem apresentar uma mensagem de erro.

# Teste atender com a fila vazia e adicionar Ana e Bruno para conferir a ordem dos atendimentos.

fila = []

while True:
    print("\n1 - Adicionar pessoa ao final da fila.")
    print("2 - Atender a primeira pessoa da fila.")
    print("3 - Mostrar a fila e sua quantidade de pessoas.")
    print("0 - Encerrar o gerenciador da fila de atendimento.")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        pessoa = input("Digite o nome da pessoa: ")
        fila.append(pessoa)
        print(f"{pessoa} foi adicionada à fila.")
    elif opcao == 2:
        if fila:
            pessoa = fila.pop(0)
            print(f"{pessoa} foi atendida.")
        else:
            print("Não há ninguém na fila para ser atendido.")
    elif opcao == 3:
        print(f"Fila: {fila}")
        print(f"Quantidade de pessoas na fila: {len(fila)}")
    elif opcao == 0:
        print("Saindo...")
        break
    else:
        print("Opção desconhecida. Tente novamente.")

