# Um estacionamento precisa calcular o valor cobrado de seus clientes de acordo com o tempo de permanência.

# Desenvolva um programa que solicite a quantidade de horas que um veículo permaneceu estacionado.

# As regras são:

# Tempo de permanência	    Valor
# Até 2 horas               R$ 10,00
# Mais de 2 até 5 horas	    R$ 20,00
# Mais de 5 horas	        R$ 30,00

# Requisitos:

# A quantidade de horas deve ser maior que zero.
# Caso seja informado um valor inválido, apresente uma mensagem.
# Exiba o valor total a pagar.

Horas = int(input("Insira as horas de permanência que o seu veículo permaneceu estacionado: "))

if Horas < 0:
    print("Horário inválido.")

elif Horas > 5:
    print("Você deve pagar R$ 30,00.")

elif Horas > 2 <= 5:
    print("Você deve pagar R$ 20,00.")

else:
    Horas >= 2
    print("Você deve pagar R$ 10,00.")

