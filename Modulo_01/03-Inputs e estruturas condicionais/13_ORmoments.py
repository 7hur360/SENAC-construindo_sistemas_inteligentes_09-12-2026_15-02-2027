# or significa ou: basta que pelo menos uma condição seja verdadeira.

# Neste exemplo, estudantes ou professores recebem um desconto:

categoria = input("Categoria (estudante, professor ou visitante): ")

if categoria == "estudante" or categoria == "professor":
    print("Desconto disponível.")
else:
    print("Sem desconto.")

# Cada lado do or precisa representar a comparação desejada.
# Escreva categoria == "professor" por completo.

# Condição A    Condição B    A and B    A or B
# True	        True	      True	     True
# True	        False	      False	     True
# False	        True	      False	     True
# False	        False	      False	     False