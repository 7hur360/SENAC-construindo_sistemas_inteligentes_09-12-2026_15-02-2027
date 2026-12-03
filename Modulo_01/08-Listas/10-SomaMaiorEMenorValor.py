notas = [8.0, 6.0, 10.0, 4.0]

print("Quantidade:", len(notas))  # 4
print("Soma:", sum(notas))        # 28.0
print("Maior:", max(notas))       # 10.0
print("Menor:", min(notas))       # 4.0


# A média pode ser calculada dividindo a soma pelo tamanho da lista:
print("Soma:", sum(notas)/len(notas)) # 7.0      

# Para uma lista vazia, sum([]) retorna 0, mas max([]) e min([]) geram ValueError. A média também precisa de proteção para evitar divisão por zero:

notas = []

if len(notas) > 0:
    print("Média:", sum(notas) / len(notas))
    print("Maior nota:", max(notas))
    print("Menor nota:", min(notas))
else:
    print("Nenhuma nota registrada.")