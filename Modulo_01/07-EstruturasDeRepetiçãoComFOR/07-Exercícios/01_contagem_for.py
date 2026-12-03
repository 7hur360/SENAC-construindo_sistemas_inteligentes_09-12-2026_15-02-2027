# O primeiro numero indica de onde começa a contagem, o segundo número indica até onde vai a contagem (não incluído) e o terceiro número indica de quanto em quanto a contagem vai ser feita. No caso, a contagem vai de 10 até 0 de 1 em 1.

# Leia um número inteiro positivo e mostre os números de 1 até ele, incluindo o limite. Se a entrada for menor ou igual a zero, mostre uma mensagem de valor inválido.

# Teste com 1, 5 e 0.

NumComeco = int(input("Digite um número inteiro positivo: "))
NumFim = NumComeco + 1
NumFimNegativo = NumComeco - 1

if NumComeco <= 0:
    print("Valor inválido!")
else:
    for numero in range(1, NumFim):
        print(numero, end=" ")