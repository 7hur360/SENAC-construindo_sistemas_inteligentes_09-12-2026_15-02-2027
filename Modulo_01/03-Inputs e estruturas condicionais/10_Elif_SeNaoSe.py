# elif permite testar outra condição quando 
# as anteriores forem falsas.

media = float(input("Digite a média de 0 a 10: "))

if media >= 7:
    print("Aprovado.")
elif media >= 5:
    print("Em recuperação.")
else:
    print("Reprovado.")

# A ordem sempre deve ser
# If > Elif > Else
# depois de utilizar o If e o Else
# é possível acrescentar infinitos Elifs
# entre eles para resperesentar as demais
# alternativas

# 15 casas decimais é o limite do float
# 6.999999999999999
# depois de 15 digitos, o número é arredondado