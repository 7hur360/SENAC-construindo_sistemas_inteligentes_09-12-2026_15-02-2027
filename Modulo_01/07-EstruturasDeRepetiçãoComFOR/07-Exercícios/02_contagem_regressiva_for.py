# Leia um inteiro maior ou igual a zero. Mostre a contagem desse número até zero e, ao final, Lançamento realizado!. Para uma entrada negativa, apresente uma mensagem de valor inválido e não realize o lançamento.

# Teste com 3, 0 e -1.

NumComeco = int(input("Digite um número inteiro positivo: "))
NumFim = NumComeco + 1
NumFimNegativo = NumComeco - 1

if NumComeco <= 0:
    print("Valor inválido!")
else:
    for numero in range(NumComeco, -1, -1):
        print(numero, end=" ")
    print("Lançamento realizado!")