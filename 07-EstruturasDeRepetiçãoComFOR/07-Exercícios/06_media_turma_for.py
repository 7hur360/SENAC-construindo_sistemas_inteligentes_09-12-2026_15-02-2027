# Leia a quantidade de alunos. Se ela for menor ou igual a zero, informe que a quantidade é inválida e não calcule a média.

# Para uma quantidade válida, utilize for para ler a nota de cada aluno. Use while para solicitar novamente qualquer nota fora da faixa de 0 a 10, sem avançar para o próximo aluno.

# Mostre a média da turma e quantos alunos obtiveram nota a partir de 7. Teste com apenas um aluno e com uma nota inválida seguida de uma válida.

quantidade_alunos = int(input("Digite a quantidade de alunos: "))
if quantidade_alunos <= 0:
    print("Quantidade de alunos inválida.")
else:
    soma_notas = 0
    contador_aprovados = 0

    for i in range(quantidade_alunos):
        while True:
            nota = float(input(f"Digite a nota do {i + 1}º aluno (0 a 10): "))
            if 0 <= nota <= 10:
                break
            else:
                print("Nota inválida. Digite novamente.")

        soma_notas += nota
        if nota >= 7:
            contador_aprovados += 1

    media_turma = soma_notas / quantidade_alunos
    print(f"A média da turma é: {media_turma:.2f}")
    print(f"Quantidade de alunos com nota a partir de 7: {contador_aprovados}")

