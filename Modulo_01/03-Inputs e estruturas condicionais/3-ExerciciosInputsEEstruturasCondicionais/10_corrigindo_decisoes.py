idade = int(input("Idade: "))
autorizacao = str(input("Possui autorização? (sim/nao): "))



if idade >= 16 and autorizacao == "sim":
    print("Participação permitida.")
else:
    print("Participação não permitida.")



# Idade = int(input("Insira sua idade: "))
# Inscricao = str(input("Você possui inscrição? Digite sim ou nao: "))

# resposta = Inscricao == "sim"

# if not (Idade >= 14 and Idade > 0 and resposta == "sim"):
#     print("N ta podendo entra")
# else:
#     print("Tá podendo entra")