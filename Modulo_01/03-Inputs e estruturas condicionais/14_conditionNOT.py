# not significa não. Ele transforma True em False e False em True.

resposta = input("O robô está em manutenção? (sim/nao): ")
em_manutencao = resposta == "sim"

if not em_manutencao:
    print("Robô disponível para uma missão.")
else:
    print("Aguarde o fim da manutenção.")

# Neste exemplo, considere somente as respostas sim e nao. 
# A comparação cria um valor booleano, que é guardado
# em em_manutencao.

# Não use bool(input()) para interpretar respostas como sim e nao.
# Todo texto não vazio, incluindo "nao" e "False", 
# é convertido para True. Compare a resposta com o texto esperado.

