# Primeiro damos um vlor fixo a variavel a
a = 4
# Depois pegamos esse valor atualde a e asssociamos a b, b passa a valer o antigo valor de a
b = a
# Agora que o antigo valo de a foi associado a b, damos outro valor a variavel a
a = 9
# c retorma a mesma coisa de 4 + 9 pois o valor inicial de a passou a ser b e a passou a valer 9
c = a + b
# a = 9, b = 4 e c = 13
# Python lê tudo de cima a baixo, por isso houve essa troca de valores
print(c)