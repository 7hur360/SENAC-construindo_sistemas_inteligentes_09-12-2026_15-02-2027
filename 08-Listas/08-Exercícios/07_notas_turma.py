# Leia a quantidade de alunos. Se for menor ou igual a zero, informe que a quantidade é inválida. Para uma quantidade válida, leia e armazene as notas, solicitando novamente qualquer nota fora da faixa de 0 a 10.

# Mostre todas as notas, a média, a maior nota, a menor nota e quantas atingiram pelo menos 7.

# Teste com apenas um aluno, com notas repetidas e com uma nota inválida seguida de uma válida.

quantidadeAlunos = int(input("Digite a quantidade de alunos: "))
if quantidadeAlunos <= 0:
    print("Quantidade inválida.")
else:
    notas = []
    for i in range(quantidadeAlunos):
        while True:
            nota = float(input(f"Digite a nota do aluno {i + 1}: "))
            if 0 <= nota <= 10:
                notas.append(nota)
                break
            else:
                print("Nota inválida. Digite novamente.")

    print("Notas:", notas)
    print("Média:", sum(notas) / len(notas))
    print("Maior nota:", max(notas))
    print("Menor nota:", min(notas))
    print("Quantidade de alunos com nota >= 7:", len([nota for nota in notas if nota >= 7]))