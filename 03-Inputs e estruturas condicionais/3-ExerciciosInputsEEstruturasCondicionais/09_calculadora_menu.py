Num1 = float(input("Insira um número: "))
Num2 = float(input("Insira outro número: "))
Calculo = int(input("=== Escolha uma opção ==="
"\n[1] para somar ( + )" \
"\n[2] para subtrair ( - )" \
"\n[3] para multiplicar ( x )" \
"\n[4] para dividir ( ÷ )" \
"\nInsira sua escolha: "))

if 1 <= Calculo <= 4:
    if Calculo == 1:
        print(f"A soma de {Num1} e {Num2} é igual a: {Num1 + Num2}")

    elif Calculo == 2:
        print(f"A subtração de {Num1} e {Num2} é igual a: {Num1 - Num2}")

    elif Calculo == 3:
        print(f"A multiplicação de {Num1} e {Num2} é igual a: {Num1 * Num2}")

    else:
        Calculo == 4
        print(f"A divisão de {Num1} e {Num2} é igual a: {Num1 / Num2}")
else:
    print("Número inserido é inválido.")