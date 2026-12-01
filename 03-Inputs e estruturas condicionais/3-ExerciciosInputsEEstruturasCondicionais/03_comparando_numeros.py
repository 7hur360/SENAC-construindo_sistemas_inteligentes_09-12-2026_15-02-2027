NumeroUm = int(input("Insira um número: "))
NumeroDois = int(input("Insira outro número: "))

if NumeroUm > NumeroDois: #verificamento de o Num1 eh maiorb (>) que Num2.
    print("O primeiro número inserido é o maior.")
elif NumeroUm < NumeroDois: #verificamento de o Num1 eh menor (<) que Num2.
    print("O segundo número inserido é o maior.")
else:
    NumeroUm == NumeroDois
    print("Os números são iguais.")



# > versao professor
numero1 = int(input("Digite um número: "))
numero2 = int(input("Digite um número: "))

if numero1 > numero2:
    print("O primeiro é maior.")
elif numero2 > numero1:
    print("O segundo é maior.")
else:
    print("Os dois números são iguais.")