# Missão 2 — Central de prioridades
# Arquivo: 02_central_prioridades.py

# A equipe dispõe de tempo limitado para analisar uma mensagem. As prioridades abaixo são regras fictícias para praticar decisões em Python.

# Recebam pelo teclado:

# a identificação da mensagem;
# o tempo disponível, em minutos, como decimal;
# o tempo necessário, em minutos, como decimal;
# a resposta à pergunta A mensagem indica risco imediato? (sim/nao):;
# a resposta à pergunta A mensagem contém uma pista recorrente? (sim/nao):.
# Regras de validação:

# Os dois tempos devem ser maiores que zero. Usem or para detectar um tempo inválido e mostrem Tempo inválido.
# As duas respostas devem ser exatamente sim ou nao. Se alguma não for, mostrem Resposta inválida.
# Não classifiquem a mensagem quando houver dados inválidos. Se houver erro nos tempos e nas respostas ao mesmo tempo, a mensagem de tempo inválido tem prioridade.
# Com dados válidos, escolham apenas um resultado, nesta ordem:

# Condição	Resultado
# Tempo necessário maior que o disponível	Solicitar apoio: tempo insuficiente
# Há tempo suficiente e existe risco imediato	Prioridade máxima
# Há tempo suficiente, não existe risco imediato e existe pista recorrente	Prioridade alta
# Há tempo suficiente e nenhuma das duas indicações está presente	Prioridade normal
# Mostrem a identificação da mensagem e o resultado. Quando houver tempo suficiente, calculem e mostrem também quantos minutos restarão depois da análise.

# Atenção ao limite: se o tempo necessário for igual ao disponível, a análise cabe no prazo e o tempo restante será zero.

# Para explicar: se há risco imediato, mas falta tempo, qual resultado aparece? Justifiquem com a ordem das condições e discutam por que um programa real precisaria de regras definidas por pessoas responsáveis por esse contexto.


# Variáveis que estão sendo solicitadas para o usuário utilizando o "input()":
identificacao = input("Digite a identificação da mensagem: ")
tempo_disponivel = float(input("Digite o tempo disponível, em minutos: "))
tempo_necessario = float(input("Digite o tempo necessário, em minutos: "))
risco_imediato = input("A mensagem indica risco imediato? (sim/nao): ")
pista_recorrente = input("A mensagem contém uma pista recorrente? (sim/nao): ")

# if os dois tempos forem inválidos, mostrem Tempo inválido. Se houver erro nos tempos e nas respostas ao mesmo tempo, a mensagem de tempo inválido tem prioridade.
if tempo_disponivel <= 0 or tempo_necessario <= 0:
    print("Tempo inválido.")

# if as duas respostas não forem exatamente sim ou nao, mostrem Resposta inválida.
if risco_imediato not in ["sim", "nao"] or pista_recorrente not in ["sim", "nao"]:
    print("Resposta inválida.")

# else, se os dados forem válidos, escolham apenas um resultado, nesta ordem:
else:
    if tempo_necessario > tempo_disponivel:
        print("Solicitar apoio: tempo insuficiente.")

    # else, se há tempo suficiente e existe risco imediato, mostrem Prioridade máxima.
    elif risco_imediato == "sim":
        print("Prioridade máxima.")

    # else, se há tempo suficiente, não existe risco imediato e existe pista recorrente, mostrem Prioridade alta.
    elif pista_recorrente == "sim":
        print("Prioridade alta.")

    # else, se há tempo suficiente e nenhuma das duas indicações está presente, mostrem Prioridade normal.
    else:
        print("Prioridade normal.")

# Tempo disponível	Tempo necessário	Risco	Pista	Resultado esperado	Saída obtida
# 60	            60	                sim	    sim		                    Prioridade máxima.
# 60                61	                sim	    sim		                    Solicitar apoio: tempo insuficiente.
# 60                30	                nao	    sim		                    Prioridade alta.
# 60                30	                nao	    nao		                    Prioridade normal.
# 60                30	                sim	    nao		                    Prioridade máxima.
# 0	                30	                nao	    nao		                    Tempo inválido.
# 60	            30	                talvez	nao		                    Resposta inválida.
# -1	            30	                talvez	nao	                        Tempo inválido.

