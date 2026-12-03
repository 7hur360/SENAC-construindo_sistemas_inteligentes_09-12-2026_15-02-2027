# Leia um inteiro e apresente sua tabuada de multiplicação de 1 até 10, utilizando for. Cada linha deve mostrar os dois fatores e o resultado.

numero = int(input("Digite um número: "))

for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")

