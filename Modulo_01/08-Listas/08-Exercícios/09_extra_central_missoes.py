# Desenvolva um menu para registrar as pontuações das missões de um robô:

# 1 - Registrar pontuação
# 2 - Mostrar relatório
# 3 - Desfazer o último registro
# 0 - Sair

# Comece com uma lista vazia de pontuações.
# Na opção 1, leia um inteiro de 0 a 100. Repita a leitura enquanto estiver fora da faixa e adicione apenas o valor válido.
# Na opção 2, mostre as pontuações na ordem de registro, a quantidade, o total, a média e a maior pontuação. Mostre também quantas missões tiveram pelo menos 70 pontos.
# Se a lista estiver vazia, o relatório deve informar que não há missões registradas, sem calcular média ou maior pontuação.
# Na opção 3, remova e mostre a última pontuação com pop(). Se a lista estiver vazia, informe que não há registro para desfazer.
# A opção 0 encerra o programa. Outras opções mostram uma mensagem de erro.
# Teste de mesa: registre 80, 60 e 100. O relatório deve mostrar três missões, total 240, média 80.0, maior pontuação 100 e duas missões com pelo menos 70 pontos. Desfaça o último registro: restarão [80, 60], com média 70.0 e uma missão com pelo menos 70 pontos.

# Desafio adicional: crie outra lista contendo somente as pontuações a partir de 70, sem modificar a lista original.

PONTUACAO_MINIMA = 70

pontuacoes = []
pontuacoes_70 = []

while True:
    print("\nMenu:")
    print("1 - Registrar pontuação")
    print("2 - Mostrar relatório")
    print("3 - Desfazer o último registro")
    print("0 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        while True:
            pontuacao = int(input("Digite a pontuação da missão (0 a 100): "))
            if 0 <= pontuacao <= 100:
                pontuacoes.append(pontuacao)
                if pontuacao >= PONTUACAO_MINIMA:
                    pontuacoes_70.append(pontuacao)
                break
            print("Pontuação inválida. Digite novamente.")

    elif opcao == 2:
        if not pontuacoes:
            print("Não há missões registradas.")
        else:
            total = sum(pontuacoes)
            media = total / len(pontuacoes)
            maior = max(pontuacoes)

            print(f"Pontuações registradas: {pontuacoes}")
            print(f"Quantidade de missões: {len(pontuacoes)}")
            print(f"Total de pontos: {total}")
            print(f"Média de pontos: {media:.1f}")
            print(f"Maior pontuação: {maior}")
            print(f"Missões com pelo menos 70 pontos: {len(pontuacoes_70)}")

    elif opcao == 3:
        if not pontuacoes:
            print("Não há registro para desfazer.")
        else:
            ultima_pontuacao = pontuacoes.pop()
            if ultima_pontuacao >= PONTUACAO_MINIMA:
                pontuacoes_70.remove(ultima_pontuacao)
            print(f"Última pontuação removida: {ultima_pontuacao}")

    elif opcao == 0:
        print("Encerrando o programa...")
        break

    else:
        print("Opção desconhecida. Tente novamente.")

