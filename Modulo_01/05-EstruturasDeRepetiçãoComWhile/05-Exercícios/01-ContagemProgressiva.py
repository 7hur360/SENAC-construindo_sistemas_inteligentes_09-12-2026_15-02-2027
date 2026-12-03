contador = int(input("Insira um número menor que 50: "))

if contador < 50:

    print(f"Iniciando contagem progressiva de {contador} até 50: ")

    while contador <= 50:
        print(contador)
        contador += 1

    print("Fim!")

else:
    print(f"Número {contador} não é menor que 50.")