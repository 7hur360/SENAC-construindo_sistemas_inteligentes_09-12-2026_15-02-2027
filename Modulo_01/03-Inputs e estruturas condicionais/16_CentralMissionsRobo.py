# Um robô só pode iniciar uma missão se tiver pelo menos 
# 50 pontos de energia e não estiver em manutenção.

nome = input("Nome do robô: ")
energia = int(input("Energia atual (0 a 100): "))
resposta = input("Está em manutenção? (sim/nao): ")

print("=== CENTRAL DE MISSÕES ===")
print("Robô:", nome)

if energia < 0 or energia > 100:    # linha de codigo que verifica se o número está entre 0 ou 100
    print("Energia inválida. Informe um valor entre 0 e 100.")
elif resposta != "sim" and resposta != "nao":   # linha que se ativará se a resposta for diferente de sim ou não.
    print("Resposta inválida. Use sim ou nao.")
else:
    em_manutencao = resposta == "sim"

    if energia >= 50 and not em_manutencao:
        print("Missão autorizada.")
        energia = energia - 30
        print("Energia após a missão:", energia)
    elif em_manutencao:
        print("Missão bloqueada: robô em manutenção.")
    else:
        print("Missão bloqueada: energia insuficiente.")

print("Atendimento encerrado.")

# O programa primeiro verifica se os valores estão dentro das opções permitidas. 
# Só depois decide sobre a missão. 
# Se houver manutenção e pouca energia ao mesmo tempo, 
# a mensagem exibida será a de manutenção, pela ordem dos testes.

# Essa validação verifica a faixa de energia depois da conversão. 
# Digitar cinquenta ainda causará um erro no int().

# Teste de mesa
# Antes de executar, acompanhe as condições usando
# alguns valores:

""" 
Energia     Manutenção      Resultado esperado
---------------------------------------------------------------
80	        nao	            Missão autorizada; energia final 50
50	        nao	            Missão autorizada; energia final 20
49	        nao	            Energia insuficiente
80	        sim	            Robô em manutenção
20	        sim	            Robô em manutenção
101	        nao	            Energia inválida
80	        talvez	        Resposta inválida
"""

# Testar exatamente o limite (50), um valor 
# abaixo (49) e um acima (51) ajuda a perceber
# diferenças entre > e >=.