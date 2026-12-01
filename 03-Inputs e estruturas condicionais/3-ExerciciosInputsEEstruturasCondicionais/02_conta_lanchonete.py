# 4.2

preco = float(input("Preço do produto: "))
quantidade = int(input("Quantidade: "))

total = preco * quantidade
percentual = 10 / 100.0 # calculo do desconto
# Para calcular porcentagem, use a fórmula básica: X% de Y = (X ÷ 100) × Y. 
# Por exemplo, 25% de 80 = 0,25 × 80 = 20.

valor_final = total - (percentual * total) # aplicando o desconto no resultado do valor da compra

if(total >= 50):
    print("Total da compra:", total, "\nDescontamento:", valor_final)#10% de desconto
else:
    print("Total da compra:", total)