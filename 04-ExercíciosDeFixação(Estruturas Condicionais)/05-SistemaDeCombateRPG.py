# Durante uma aventura, um personagem encontra um inimigo e precisa decidir se consegue derrotá-lo.

# Solicite:

# Nome do personagem.
# Vida atual.
# Pontos de ataque.
# Vida do inimigo.
# Pontos de defesa do inimigo.
# Calcule o dano causado:

# dano = ataque - defesa
# Considere as seguintes regras:

# Se a vida do personagem for menor ou igual a zero, ele não poderá atacar.
# Se o dano for menor ou igual a zero, o ataque não causará dano.
# Se o dano for maior ou igual à vida do inimigo, o inimigo será derrotado.
# Caso contrário, o inimigo sobreviverá. Exiba a vida restante dele.
# Desafio: Impedir que a vida restante do inimigo fique negativa.

print("=== Status do personagem ===")
Personagem = input("Nome do personagem: ")
VidaPersonagem = float(input("Vida atual: "))
Ataque = float(input("Pontos de ataque: "))

print("=== Status do inimigo ===")
Inimigo = input("Nome do inimigo: ")
VidaInimigo = float(input("Vida do inimigo: "))
Defesa = float(input("Pontos de defesa do inimigo: "))

print("=== Resultado do combate ===")

if VidaPersonagem <= 0:
    print(f"{Personagem} não pode atacar porque está derrotado.")
elif Ataque - Defesa <= 0:
    print("O ataque não causou dano.")
else:
    dano = Ataque - Defesa
    if dano >= VidaInimigo:
        print(f"{Inimigo} foi derrotado por {Personagem}!")
    else:
        VidaInimigo -= dano
        if VidaInimigo < 0:
            VidaInimigo = 0
        print(f"{Inimigo} sobreviveu com {VidaInimigo} de vida restante.")