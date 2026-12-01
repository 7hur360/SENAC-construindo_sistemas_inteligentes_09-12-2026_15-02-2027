
# Antes de investigar uma mensagem, a equipe precisa organizar os dados disponíveis.

# Recebam pelo teclado:

# o nome ou apelido do analista;
# a identificação da mensagem, como texto, por exemplo MSG-007;
# a quantidade de grupos de símbolos, como inteiro;
# o tempo estimado para analisar cada grupo, em minutos, como decimal.
# Regras:

# A quantidade de grupos e o tempo por grupo devem ser maiores que zero.
# Se qualquer um desses valores for inválido, mostrem Dados inválidos e não calculem o tempo total.
# Se os dados forem válidos, calculem o tempo total estimado: quantidade de grupos multiplicada pelo tempo por grupo.
# Apresentem uma ficha com o analista, a identificação, a quantidade de grupos e o tempo total em minutos.
# Se o total for menor ou igual a 60 minutos, mostrem Análise dentro do prazo; caso contrário, mostrem Reorganizar o trabalho.
# Para explicar: por que a identificação é texto mesmo quando contém algarismos? Por que é adequado usar float() para o tempo por grupo?

# - 

# Variáveis que estão sendo solicitadas para o usuário utilizando o "input()":
nomeAnalista = input("Digite o nome ou apelido do analista: ")
identificacao = input("Digite a identificação da mensagem (ex: MSG-007): ")
quantidadeGrupos = int(input("Digite a quantidade de grupos de símbolos: "))
tempoPorGrupo = float(input("Digite o tempo estimado para analisar cada grupo, em minutos: "))

# Se a quantidade de grupos e o tempo por grupo forem menores ou iguais a zero, mostrem Dados inválidos e não calculem o tempo total.
if quantidadeGrupos <= 0 or tempoPorGrupo <= 0:
    print("Dados inválidos.")

# Senão, se os dados forem válidos, calculem o tempo total estimado e apresentem a ficha de análise:
else:
    tempoTotal = quantidadeGrupos * tempoPorGrupo
    print("\nFicha de Análise:")
    print(f"Analista: {nomeAnalista}")
    print(f"Identificação da mensagem: {identificacao}")
    print(f"Quantidade de grupos: {quantidadeGrupos}")
    print(f"Tempo total estimado: {tempoTotal:.2f} minutos")

    # Se o total for menor ou igual a 60 minutos, mostrem Análise dentro do prazo; caso contrário, mostrem Reorganizar o trabalho.
    if tempoTotal <= 60:
        print("Análise dentro do prazo.")

    # Senão, se o total for maior que os 60 minutos, mostrem Reorganizar o trabalho.
    else:
        print("Reorganizar o trabalho.")

# Grupos	Minutos por grupo   Resultado esperado  Saída obtida
# 10	    5.0		                                Análise dentro do prazo.
# 12	    5.0		                                Análise dentro do prazo.
# 13	    5.0		                                Reorganizar o trabalho.
# 0	        5.0		                                Dados inválidos.
# 10	    -1.0		                            Dados inválidos.

