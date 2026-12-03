livros_disponiveis = 40
print(f"Inicial: {livros_disponiveis}")

livros_disponiveis += 12
print(f"Após receber 12 livros novos: {livros_disponiveis}")

livros_disponiveis -= 9
print(f"Após emprestar 9 livros: {livros_disponiveis}")

livros_disponiveis += 4
print(f"Após receber devolução de 4 livros: {livros_disponiveis}")

livros_disponiveis -= 6
print(f"Após emprestar mais 6 livros: {livros_disponiveis}")

#---
#---

# Previsões:
# Inicial: 40
# Após +12: 40 + 12 = 52
# Após -9:  52 - 9  = 43
# Após +4:  43 + 4  = 47
# Após -6:  47 - 6  = 41

livros_disponiveis = 40
print(f"Inicial: {livros_disponiveis}")          # Previsão: 40 ✓

livros_disponiveis = livros_disponiveis + 12
print(f"Após receber 12 livros novos: {livros_disponiveis}")  # Previsão: 52 ✓

livros_disponiveis = livros_disponiveis - 9
print(f"Após emprestar 9 livros: {livros_disponiveis}")       # Previsão: 43 ✓

livros_disponiveis = livros_disponiveis + 4
print(f"Após receber devolução de 4 livros: {livros_disponiveis}")  # Previsão: 47 ✓

livros_disponiveis = livros_disponiveis - 6
print(f"Após emprestar mais 6 livros: {livros_disponiveis}")  # Previsão: 41 ✓   