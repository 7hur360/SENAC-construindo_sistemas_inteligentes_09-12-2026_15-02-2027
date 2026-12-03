# Desenvolva um programa que receba três números representando os lados de um possível triângulo.

# Para formar um triângulo, os três lados devem ser positivos e satisfazer:

# a+b>c E a+c>b E b+c>a
# Caso seja possível formar um triângulo, classifique-o:

# Tipo	Condição
# Equilátero	Três lados iguais
# Isósceles	Exatamente dois lados iguais
# Escaleno	Três lados diferentes
# Se os valores não formarem um triângulo, mostre Triângulo inválido.

# Desafio: Realize primeiro a validação e somente depois a classificação.

lado1 = float(input("Digite o valor do primeiro lado: "))
lado2 = float(input("Digite o valor do segundo lado: "))
lado3 = float(input("Digite o valor do terceiro lado: "))

if lado1 <= 0 or lado2 <= 0 or lado3 <= 0:
    print("Triângulo inválido.")
else:
    if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
        if lado1 == lado2 == lado3:
            print("Triângulo equilátero.")
        elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
            print("Triângulo isósceles.")
        else:
            print("Triângulo escaleno.")
    else:
        print("Triângulo inválido.")