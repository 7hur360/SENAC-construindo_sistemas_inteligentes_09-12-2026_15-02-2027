import os
clear = lambda: os.system('cls')
clear()

# -

Numero = int(input("Insira um número: "))
Tabuada = 1


print(f"Iniciando tabuáda do {Numero}: ")

while Tabuada <= 10:
    print(f"{Numero} x {Tabuada} = {Numero * Tabuada}")
    Tabuada += 1



print("Fim!")

