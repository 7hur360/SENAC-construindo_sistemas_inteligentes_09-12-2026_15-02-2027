nome_da_oficina = "Robótica para iniciantes"
sala = "Laboratório 2"
quantidade_de_vagas = 24
duracao_em_horas = 2.5
inscricoes_abertas = True

print("Nome da oficina:", nome_da_oficina)
print("Sala:", sala)
print("Quantidade de vagas:", quantidade_de_vagas)
print("Duração em horas:", duracao_em_horas)
print("inscrições abertas", inscricoes_abertas)

#-Tipos das Variáveis:

print("Nome da oficina:", (type(nome_da_oficina))) #string(str)
print("Sala:", (type(sala))) #string(str)
print("Quantidade de vagas:", (type(quantidade_de_vagas))) #inteiro(int)
print("Duração em horas:", (type(duracao_em_horas))) #float
print("inscrições abertas", (type(inscricoes_abertas))) #bool

#Arrumar com o esquema de três aspas posteriormente para não precisar
#utilizar tantos "Prints"

#---
#---

# Variáveis do cadastro
nome_oficina = "Robótica para iniciantes"   # str
sala = "Laboratório 2"                       # str
vagas = 24                                   # int
duracao_horas = 2.5                          # float
inscricoes_abertas = True                    # bool

# Ficha
print("=== OFICINA ===")
print(f"Nome: {nome_oficina}")
print(f"Sala: {sala}")
print(f"Vagas: {vagas}")
print(f"Duração: {duracao_horas} h")
print(f"Inscrições abertas: {inscricoes_abertas}")

# Tipos
print()
print(f"nome_oficina:        {type(nome_oficina)}")
print(f"sala:                {type(sala)}")
print(f"vagas:               {type(vagas)}")
print(f"duracao_horas:       {type(duracao_horas)}")
print(f"inscricoes_abertas:  {type(inscricoes_abertas)}")   

# O que cada tipo representa neste cadastro:

# Tipo      Variável                Papel no cadastro

# str       nome_oficina, sala      Textos — rótulos e endereços que não participam de contas.
# int       vagas                   Número inteiro — contagem exata de lugares; não faz sentido ter 24,3 vagas.
# float     duracao_horas           Número decimal — a duração pode ter fração de hora (2,5 h = 2 h 30 min).
# bool      inscricoes_abertas      Verdadeiro/Falso — estado binário: ou as inscrições estão abertas ou não.