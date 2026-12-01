energia = int(input("Energia do robô: "))

if energia < 20: #somente se for menor que vinte
    print("Energia baixa.")
    print("Procure uma estação de recarga.")
else:
    print("Energia estável")

print("Verificação concluída.")

# dois pontos e identacao depois de cada
# "if" e "else" para que o restante seja 
# reconhecido como parte deles / subordinados.