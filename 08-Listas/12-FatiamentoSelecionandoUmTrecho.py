itens = ["corda", "água", "mapa", "lanterna"]

# ["corda", "água", "mapa", "Lanterna"]
#    0,       1,      2,       3

print(itens[1:3])  # ['água', 'mapa']
print(itens[:2])   # ['corda', 'água']
print(itens[2:])   # ['mapa', 'lanterna']

print(itens[0:]) # imprime tudo
print(itens[:])  # imprime tudo
print(itens)     # imprime tudo

print(itens[:-1]) # imprime do início até o final, exceto o último elemento.
print(itens[-1:]) # imprime do último elemento até o final.

print(itens[1:3]) # imprime do índice 1 até o índice 2.
print(itens[1:]) # imprime do índice 1 até o final.
print(itens[:3]) # imprime do início até o fim.

print(itens[0:3])
# ['corda', 'água', 'mapa']

print(itens[:3])
# ['corda', 'água', 'mapa']

print(itens[1:])
# ['água', 'mapa', 'lanterna']

print(itens[-1:])
# ['Lanterna']

print(itens[-2:])
# ['mapa', 'lanterna']

print(itens[-4:])
# ['corda', 'água', 'mapa', 'lanterna']