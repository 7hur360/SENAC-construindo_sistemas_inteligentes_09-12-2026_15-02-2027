#condicoes aninhados, um "if" dentro do outro.

#Podemos fazer uma segunda decisão dentro da primeira. 
# Isso é chamado de aninhamento.

quantidade = int(input("Quantidade desejada: "))
estoque = 10

if quantidade > 0:
    if quantidade <= estoque:
        estoque = estoque - quantidade
        print("Pedido confirmado.")
        print("Estoque restante:", estoque)
    else:
        print("Estoque insuficiente.")
else:
    print("A quantidade deve ser maior que zero.")

# O primeiro teste verifica se a quantidade é positiva. 
# O segundo só acontece quando o primeiro é verdadeiro.

# Observe o recuo: o "else" se alinha ao "if" ao qual pertence.

