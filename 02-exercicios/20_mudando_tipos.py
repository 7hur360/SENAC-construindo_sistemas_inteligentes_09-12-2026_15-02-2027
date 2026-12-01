# Crie uma variável chamada informacao. Ela deverá receber, nesta ordem:

# o texto "42";
# o número inteiro 42;
# o número decimal 42.0;
# o valor booleano False.
# Após cada atribuição, mostre o valor e o resultado de type(informacao).

# Escreva um comentário explicando a diferença entre "42" e 42. 
# Ao final, explique se a variável guarda os quatro valores ao mesmo tempo ou apenas o último valor atribuído.

# Escreva um comentário explicando a diferença entre "42" e 42. Ao final, explique se a variável guarda os quatro valores ao mesmo tempo ou apenas o último valor atribuído.

#-

# "42" é uma string (sequência de caracteres); 42 é um inteiro (número)
# A diferença está no tipo: str não pode ser usado em operações aritméticas diretamente.

informacao = "42"
print(informacao, type(informacao))

informacao = False
print(informacao, type(informacao))   

# A variável informacao não guarda os quatro valores ao mesmo tempo. Em Python,
# uma variável é um rótulo (nome) que aponta para um objeto na memória. A cada nova
# atribuição (=), o rótulo é "removido" do objeto anterior e "colado" no novo. Ao final
# do código, informacao aponta apenas para False (um bool). 
# Os objetos "42", 42 e 42.0 deixaram de ser referenciados por esse nome
# (e, se nenhuma outra variável os referenciar, são liberados pela coleta de lixo).

