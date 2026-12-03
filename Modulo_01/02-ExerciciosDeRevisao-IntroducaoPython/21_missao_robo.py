# Você vai simular uma missão utilizando apenas variáveis e operações sequenciais.

# Crie o estado inicial do robô:

# Informação	                    Valor inicial
# Nome                              "Atlas"
# Energia                           100
# Distância percorrida, em metros	0
# Amostras coletadas	            0
# Missão em andamento	            True

# Mostre uma ficha inicial. Depois simule os acontecimentos nesta ordem:

# O robô percorre 120 metros e consome 20 pontos de energia.
# Coleta 3 amostras e consome 15 pontos de energia.
# Recarrega 10 pontos de energia.
# Percorre mais 80 metros e consome 25 pontos de energia.
# Coleta mais 2 amostras e consome 10 pontos de energia.
# Encerra a missão: atribua False à variável que indica se a missão está em andamento.
# Atualize as variáveis correspondentes em cada etapa. Mostre uma mensagem após cada acontecimento e, no final, apresente uma ficha com todos os valores atualizados.

# Parte extra: considerando que a missão durou 4 minutos, calcule a distância média percorrida por minuto e mostre o resultado com a unidade metros por minuto.

# Estado inicial
nome = "Atlas"
energia = 100
distancia = 0
amostras = 0
missao = True

# Ficha inicial
print("=== FICHA INICIAL ===")
print(f"Nome: {nome}")
print(f"Energia: {energia}")
print(f"Distância: {distancia} m")
print(f"Amostras: {amostras}")
print(f"Missão em andamento: {missao}")
print()

# Etapa 1: percorre 120 m, consome 20 de energia
distancia = distancia + 120
energia = energia - 20
print(f"[1] Percorreu 120 m. Energia: {energia}, Distância: {distancia} m")

# Etapa 2: coleta 3 amostras, consome 15 de energia
amostras = amostras + 3
energia = energia - 15
print(f"[2] Coletou 3 amostras. Energia: {energia}, Amostras: {amostras}")

# Etapa 3: recarrega 10 pontos de energia
energia = energia + 10
print(f"[3] Recarregou 10 pontos. Energia: {energia}")

# Etapa 4: percorre mais 80 m, consome 25 de energia
distancia = distancia + 80
energia = energia - 25
print(f"[4] Percorreu mais 80 m. Energia: {energia}, Distância: {distancia} m")

# Etapa 5: coleta mais 2 amostras, consome 10 de energia
amostras = amostras + 2
energia = energia - 10
print(f"[5] Coletou mais 2 amostras. Energia: {energia}, Amostras: {amostras}")

# Etapa 6: encerra a missão
missao = False
print(f"[6] Missão encerrada. Missão em andamento: {missao}")

# Ficha final
print()
print("=== FICHA FINAL ===")
print(f"Nome: {nome}")
print(f"Energia: {energia}")
print(f"Distância: {distancia} m")
print(f"Amostras: {amostras}")
print(f"Missão em andamento: {missao}")

# Parte extra: distância média por minuto
duranca = 4  # minutos
distancia_media = distancia / duranca
print()
print(f"Distância média: {distancia_media} m/min")   

#-

