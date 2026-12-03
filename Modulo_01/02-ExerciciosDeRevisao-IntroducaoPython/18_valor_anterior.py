# Leia o programa sem executá-lo:

# saldo = 80
# saldo_anterior = saldo

# saldo = saldo - 25
# saldo = saldo + 10

# print("Saldo anterior:", saldo_anterior)
# print("Saldo atual:", saldo)

# 1. Anote em comentários os valores que serão mostrados.
# 2. Execute o código para conferir.
# 3. Explique por que saldo_anterior mantém o valor que recebeu na atribuição, mesmo depois das mudanças em saldo.
# 4. Acrescente uma despesa de 15 ao saldo atual e mostre novamente as duas variáveis.

saldo = 80
saldo_anterior = saldo  # saldo_anterior recebe o valor 80

saldo = saldo - 25      # saldo vira 55
saldo = saldo + 10      # saldo vira 65

print("Saldo anterior:", saldo_anterior)  # 80
print("Saldo atual:", saldo)              # 65

# Nova despesa
saldo = saldo - 15      # saldo vira 50

print("Saldo anterior:", saldo_anterior)  # 80
print("Saldo atual:", saldo)              # 50   