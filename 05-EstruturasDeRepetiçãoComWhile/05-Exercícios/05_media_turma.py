"""Solicite quantos alunos existem em uma turma.
Em seguida, leia a nota de cada aluno e calcule a média geral.
A quantidade de alunos deve ser maior que zero."""



QntAlunos = int(input("Digite a quantidade de alunos: "))

contador = 1
soma_notas = 0

if QntAlunos <= 1:
    print("A quantidade de alunos deve ser maior que zero.")
else:

    while contador <= QntAlunos:
        nota = float(input(f"Digite a nota do {contador}º aluno: "))
        soma_notas += nota
        contador += 1

    media = soma_notas / QntAlunos if QntAlunos > 0 else 0
    print(f"A média geral da turma é: {media}")



# Notas = int(input("Digite a nota do aluno: "))

# while Notas < QntAlunos:
#     Notas = int(input("Digite a nota do aluno: "))

    




    # for i in range(QntAlunos):
    #     Nota = float(input(f"Digite a nota do aluno {i + 1}: "))
    #     Notas.append(Nota)

    # Media = sum(Notas) / len(Notas)
    # print(f"A média geral da turma é: {Media}")