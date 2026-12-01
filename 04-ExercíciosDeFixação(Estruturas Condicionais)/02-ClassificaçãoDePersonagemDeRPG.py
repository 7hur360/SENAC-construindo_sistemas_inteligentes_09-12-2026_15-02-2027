# Um jogo de RPG classifica seus aventureiros de acordo com o nível alcançado.

# Solicite o nome e o nível de um personagem e determine sua classificação:

# Nível	            Classificação
# 1 a 5	            Aprendiz
# 6 a 15	        Guerreiro
# 16 a 30	        Veterano
# 31 ou superior	Lendário

# Requisitos:

# Não permita níveis menores que 1.
# Mostre o nome do personagem e sua classificação.
# Utilize if, elif e else.

Aventureiro = str(input("Insira o nome do Aventureiro: "))
Nível = int(input("Insira o Nível do Aventureiro: "))

if Nível > 0:
    if Nível >= 31:
        print(f"A classificação do aventureiro {Aventureiro} é Lendário")
    
    elif 16 <= Nível <= 30:
        print(f"A classificação do aventureiro {Aventureiro} é Veterano.")

    elif 6 <= Nível <= 15:
        print(f"A classificação do aventureiro {Aventureiro} é Guerreiro.")

    else:
        1 == Nível <= 5
        print(f"A classificação do aventureiro {Aventureiro} é Aprendiz.")
else:
    print("Não é permitido níveis menores que 1.")

