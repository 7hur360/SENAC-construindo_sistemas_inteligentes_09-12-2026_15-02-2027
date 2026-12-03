# Durante uma repetição, frequentemente precisamos contar acontecimentos ou somar valores.

# Contador
# Um contador registra quantas vezes alguma coisa aconteceu.

# Podemos aumentar ou diminuir seu valor:

# contador += 1  # Aumenta em 1
# contador -= 1  # Diminui em 1

# Também podemos aumentar de dois em dois, por exemplo, utilizando contador += 2.

# Acumulador
# Um acumulador guarda um resultado que vai sendo atualizado a cada repetição.

# Exemplo: solicitar três números e calcular sua soma.

contador = 1
soma = 0

while contador <= 3:
    numero = int(input("Digite um número: "))

    soma += numero
    contador += 1

print("Soma total:", soma)

# Se o usuário informar 10, 20 e 30:

# Repetição     Número      Soma
# 1ª	        10	        10
# 2ª	        20	        30
# 3ª	        30	        60
# Resultado: Soma total: 60

# Observe que utilizamos duas variáveis com finalidades diferentes:

# contador: controla a quantidade de repetições.
# soma: acumula os números informados.
