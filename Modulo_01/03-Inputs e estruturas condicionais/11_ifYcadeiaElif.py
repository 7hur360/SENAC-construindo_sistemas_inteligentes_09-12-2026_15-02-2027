# Use if independentes quando mais de uma ação puder acontecer:

# dois IFs são usados para realizar dois testes independentes um do outro.


# > temperatura = float(input("Temperatura: "))

# > if temperatura >= 30:
# >     print("Dia quente.")

# > if temperatura >= 35:
# >     print("Calor intenso.")


# Para 36, as duas mensagens aparecem. Cada if faz seu próprio teste.

# Use uma cadeia if / elif / else quando quiser escolher apenas um caminho entre as alternativas:

temperatura = float(input("Temperatura: "))

if temperatura >= 35:
    print("Calor intenso.")
elif temperatura >= 30:
    print("Dia quente.")
else:
    print("Temperatura abaixo de 30 graus.")