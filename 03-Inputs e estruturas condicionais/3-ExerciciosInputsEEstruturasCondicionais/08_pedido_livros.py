Pedidos = int(input("Insira quantos livros você deseja: "))
LivrosDisponíveis = 8

print("Você pediu:", Pedidos)

if Pedidos > 0:
    if Pedidos <= LivrosDisponíveis:
        LivrosDisponíveis = LivrosDisponíveis - Pedidos
        print("Estoque restante:", LivrosDisponíveis)
    else:
        print("Estoque insuficiente.")
else:
    print("A quantidade deve ser maior que zero.")
# ---