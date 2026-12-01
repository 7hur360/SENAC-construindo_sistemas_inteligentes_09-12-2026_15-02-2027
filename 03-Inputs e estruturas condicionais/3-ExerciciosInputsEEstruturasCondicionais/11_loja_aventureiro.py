Aventureiro = str(input("Insira o nome do Aventureiro: "))
Ouro = int(input("Ouro do aventureiro: "))

if Ouro <= 0:
    print("Quantidade de ouro inválida")

else:
    Loja = int(input("=== Escolha uma opção ==="
    "\n[1] poção de vida (25 moedas)" \
    "\n[2] para escudo (60 moedas)" \
    "\n[3] para espada (100 moedas)" \
    "\n> Insira a opção desejada: "))

if 1 <= Loja <= 3:
    if Loja == 1:
        print(f"+1 Poção de vida (-25 Ouros), você atualmente está com {Ouro - 25} Peças Ouros.")

    elif Loja == 2:
        print(f"+1 Escudo (-60 Ouros), você atualmente está com {Ouro - 60} Peças Ouros.")

    else:
        Loja == 3
        print(f"+1 Espada (-100 Ouros), você atualmente está com {Ouro - 100} Peças Ouros.")
else:
    print("Número inserido é inválido.")