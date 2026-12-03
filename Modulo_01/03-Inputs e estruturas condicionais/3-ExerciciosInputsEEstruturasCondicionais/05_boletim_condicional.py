Nota1 = int(input("Fala uma nota: "))
Nota2 = int(input("Fala outra nota: "))

if Nota1 and Nota2 < 0 or Nota1 and Nota2 > 10:
    print("N ta certo essa nota aí")

elif Nota1 and Nota2 > 7:
    print("Aprovamento, congratulations")

elif Nota1 and Nota2 >= 5 or Nota1 and Nota2 < 7:
    print("Recuperamento, melhore")

elif Nota1 and Nota2 < 5:
    print("Reprovamento, sinto muito.")