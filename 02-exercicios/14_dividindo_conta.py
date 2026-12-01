preco_pizza = 48.00
preco_bebida = 12.00
quantidade_amigos = 4

print("Conta a ser paga:", preco_pizza + preco_bebida) 
#total da conta a ser paga: 60 Dinheiros

print("Quanto cada amigo deverá pagar:", 60.00 / quantidade_amigos)
#Cálculo de quanto cada amigo deverá pagar

print(type(60.00 / quantidade_amigos))

#---
#---

# Variáveis
pizza = 48.00
bebida = 12.00
amigos = 4

# Cálculos
total = pizza + bebida
por_pessoa = total / amigos

# Saída
print(f"Total da conta: R$ {total:.2f}")
print(f"Valor por pessoa: R$ {por_pessoa:.2f}")
print(f"Tipo do valor por pessoa: {type(por_pessoa)}")   

# O resultado é int ou float?

# É sempre float, mesmo quando a divisão "daria certo" sem centavos. 
# A razão é dupla:

# 1. Os operandos já são float. Como 48.00 e 12.00 têm ponto decimal, total é 60.0 (float).
# Dividir um float por um int resulta em float.

# 2. Em Python 3, o operador / sempre retorna float. 
# Mesmo se escrevêssemos 60 / 4 (inteiros), o resultado seria 15.0 (float). 
# A divisão verdadeira (/) nunca produz int. Para obter um inteiro, 
# seria necessário usar // (divisão inteira) ou converter com int().