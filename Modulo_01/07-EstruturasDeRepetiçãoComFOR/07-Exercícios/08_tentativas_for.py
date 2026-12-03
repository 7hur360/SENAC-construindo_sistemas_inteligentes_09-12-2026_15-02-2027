# Defina o código fictício "ROBO123". Dê ao usuário no máximo três tentativas para acertá-lo.

# Mostre o número da tentativa antes de cada leitura. Se acertar, encerre o laço com break e informe o sucesso. Se errar todas, informe que as tentativas acabaram.

# Teste um acerto na primeira tentativa, um acerto na terceira e três erros.

codigo_secreto = "ROBO123"

for tentativa in range(1, 4):
    codigo_usuario = input(f"Tentativa {tentativa}: Digite o código: ")
    
    if codigo_usuario == codigo_secreto:
        print("Código correto! Acesso concedido.")
        break

else:
    print("Tentativas acabaram. Acesso negado.")

