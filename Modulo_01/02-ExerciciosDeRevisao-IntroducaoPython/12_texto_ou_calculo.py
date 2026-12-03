#As duas primeiras linhas apresentaram resultados diferentes porque
# as aspas ("") apresentam apenas texto

print("12 + 3") #12 + 3
print(12 + 3) #15
print("Resultado:", 12 + 3) #Resultado: 15
print("12", "3") #12 3

#---
#---

# - Antes de executar, escreva em comentários o que acredita que cada linha mostrará:

# - Depois execute e compare suas previsões com a saída.
# - Explique em um comentário por que as duas primeiras linhas produzem resultados diferentes.

# "12 + 3" é uma string: o Python imprime os caracteres exatamente como estão
print("12 + 3")        # Previsão: 12 + 3

# 12 + 3 é uma expressão aritmética: o Python calcula antes de imprimir
print(12 + 3)          # Previsão: 15

# "Resultado:" é string; 12 + 3 é expressão; print separa com espaço
print("Resultado:", 12 + 3)  # Previsão: Resultado: 15

# Duas strings separadas por vírgula; print insere espaço entre elas
print("12", "3")       # Previsão: 12 3   

# As duas primeiras linhas são diferentes porque em resumo: 
# aspas = texto, sem aspas = expressão a ser calculada. 
# A presença ou ausência das aspas muda o tipo do argumento (str vs int) e, 
# consequentemente, o que print exibe.