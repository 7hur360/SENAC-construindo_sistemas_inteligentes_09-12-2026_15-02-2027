# Leia oito inteiros e armazene-os em uma lista. Percorra essa lista para criar outra contendo apenas os números pares. Mostre as duas listas. Preserve a ordem e os repetidos.

# Lembre-se: numero % 2 == 0 identifica um par, incluindo zero e pares negativos. Teste também uma execução sem nenhum par.

numeros = []

# O "i" representa o índice do loop, que vai de 0 a 7, permitindo a entrada de 8 números inteiros.
for i in range(8):
    numero = int(input("Digite um número inteiro: "))
    numeros.append(numero)

pares = []

# O loop percorre cada número na lista "números" e verificado se é par usando o operador módulo (%). Se for par, é adicionado à lista "pares".
for n in numeros:

    # O operador módulo (%) retorna o resto da divisão de n por 2. Se o resto for zero, significa que n é par.
    if n % 2 == 0:
        pares.append(n)

print("Lista original:", numeros)
print("Números pares:", pares)

