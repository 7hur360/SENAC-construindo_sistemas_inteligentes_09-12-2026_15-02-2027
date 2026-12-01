# 15 casas decimais é o limite do float
# 6.999999999999999
# depois de 15 digitos, o número é arredondado

media = float(input("Digite a média de 0 a 10: "))

if media >= 7:
    print(f"Média: {media:.2f}, Aprovado.") # O ".2f" delimita o numero máximo de casas decimais. (será sempre arredondado para cima, nunca para baixo)"
elif media >= 5:
    print(f"Média: {media:.2f}, Em recuperação.")
else:
    print(f"Média: {media:.2f}, Reprovado.")