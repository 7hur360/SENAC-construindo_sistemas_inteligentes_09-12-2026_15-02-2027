# and significa "e": que faz com que as duas 
# condições precisam ser verdadeiras.

# Uma oficina aceita pessoas a partir de 14 anos, desde que exista vaga:

idade = int(input("Idade: "))
vagas = int(input("Vagas disponíveis: "))

if idade >= 14 and vagas > 0:
    print("Inscrição permitida.")
else:
    print("Inscrição não permitida.")

# Ter a idade mínima não basta se as vagas acabaram.
