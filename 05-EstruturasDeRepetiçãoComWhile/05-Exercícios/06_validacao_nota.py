# Solicite uma nota entre 0 e 10.

# Enquanto o usuário informar um valor fora desse intervalo, apresente Nota inválida e solicite novamente.

# Quando uma nota válida for informada, mostre Nota registrada com sucesso!.

while True: 
    nota = float(input("Digite uma nota entre 0 e 10: "))
    
    if 0 <= nota <= 10:
        print("Nota registrada com sucesso!")
        break
    else:
        print("Nota inválida. Tente novamente.")